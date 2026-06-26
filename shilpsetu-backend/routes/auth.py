from flask import Blueprint
auth_bp = Blueprint(
    "auth",
    __name__
)
from flask import request, jsonify
from models import db, User, ArtisanProfile
import bcrypt

from utils.jwt_helper import (
    generate_token,
    verify_token
)

auth_bp = Blueprint(
    "auth",
    __name__
)

@auth_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    full_name = data.get("fullName")
    email = data.get("email")
    phone = data.get("phone")
    password = data.get("password")
    role = data.get("role", "buyer")
    bio = data.get("bio")
    location = data.get("location")
    specialization = data.get("specialization")
    years_experience = data.get("yearsExperience")
    instagram_url = data.get("instagramUrl")
    website_url = data.get("websiteUrl")

    # Validation
    if not full_name or not email or not phone or not password:
        return jsonify({
            "message": "All fields are required"
        }), 400

    existing_user = User.query.filter_by(
        email=email
    ).first()

    if existing_user:
        return jsonify({
            "message": "Email already exists"
        }), 400
    
    existing_phone = User.query.filter_by(
        phone=phone
    ).first()

    if existing_phone:
        return jsonify({
            "message": "Phone number already exists"
        }), 400
    
    if role == "artisan":

        if not location or not specialization:
            return jsonify({
                "message": "Location and specialization are required for artisans"
            }), 400

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    new_user = User(
        full_name=full_name,
        email=email,
        phone=phone,
        password_hash=hashed_password.decode(),
        role=role
    )

    db.session.add(new_user)
    db.session.commit()

    if role == "artisan":

        artisan_profile = ArtisanProfile(
            user_id=new_user.id,
            bio=bio,
            location=location,
            specialization=specialization,
            years_experience=years_experience,
            instagram_url=instagram_url,
            website_url=website_url,
            verified=False
        )

        db.session.add(artisan_profile)
        db.session.commit()

    token = generate_token(new_user)

    return jsonify({
        "message": "Registration successful",
        "token": token,
        "user": {
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email,
            "phone": new_user.phone,
            "role": new_user.role
        }
    }), 201

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    user = User.query.filter_by(
        email=email
    ).first()

    if not user:

        return jsonify({
            "message": "Invalid credentials"
        }), 401

    password_valid = bcrypt.checkpw(
        password.encode("utf-8"),
        user.password_hash.encode("utf-8")
    )

    if not password_valid:

        return jsonify({
            "message": "Invalid credentials"
        }), 401

    token = generate_token(user)

    return jsonify({
        "token": token,
        "user": {
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role
        }
    })

@auth_bp.route("/profile", methods=["GET"])
def profile():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:

        return jsonify({
            "message":"Token missing"
        }), 401

    token = auth_header.split(" ")[1]

    payload = verify_token(token)

    if not payload:

        return jsonify({
            "message":"Invalid token"
        }), 401

    user = User.query.get(payload["id"])

    return jsonify({
        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "role": user.role
    })