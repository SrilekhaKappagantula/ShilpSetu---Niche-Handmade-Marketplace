"""
ShilpSetu - Artisan Module APIs
Handles artisan profiles, stories, and dashboard data
"""

from flask import Blueprint, request, jsonify, current_app
from utils.jwt_helper import verify_token

from models import db, User, ArtisanProfile, ArtisanStory, Product, Category
from datetime import datetime
from functools import wraps
import os

artisan_bp = Blueprint('artisans', __name__, url_prefix='/api/artisans')
def get_current_user():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:
        return None

    try:
        token = auth_header.split(" ")[1]
    except:
        return None

    return verify_token(token)

@artisan_bp.route("/me", methods=["GET"])
def get_artisan_profile():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    user_id = payload["id"]

    user = User.query.get(user_id)

    profile = ArtisanProfile.query.filter_by(
        user_id=user_id
    ).first()

    product_count = Product.query.filter_by(
        artisan_id=user_id
    ).count()

    story_count = ArtisanStory.query.filter_by(
        artisan_id=user_id
    ).count()

    return jsonify({

        "id": user.id,

        "full_name": user.full_name,
        "email": user.email,
        "phone": user.phone,
        "profile_image": user.profile_image,

        "bio": profile.bio if profile else "",
        "location": profile.location if profile else "",
        "specialization": profile.specialization if profile else "",
        "years_experience": profile.years_experience if profile else 0,

        "instagram_url":
            profile.instagram_url if profile else "",

        "website_url":
            profile.website_url if profile else "",

        "verified":
            profile.verified if profile else False,

        "stats": {
            "products": product_count,
            "stories": story_count
        }
    })


@artisan_bp.route("/me", methods=["PUT"])
def update_artisan_profile():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    user_id = payload["id"]

    user = User.query.get(user_id)

    profile = ArtisanProfile.query.filter_by(
        user_id=user_id
    ).first()

    if not profile:

        profile = ArtisanProfile(
            user_id=user_id
        )

        db.session.add(profile)

    data = request.get_json()

    user.full_name = data.get(
        "full_name",
        user.full_name
    )

    user.phone = data.get(
        "phone",
        user.phone
    )

    profile.bio = data.get(
        "bio",
        profile.bio
    )

    profile.location = data.get(
        "location",
        profile.location
    )

    profile.specialization = data.get(
        "specialization",
        profile.specialization
    )

    profile.years_experience = data.get(
        "years_experience",
        profile.years_experience
    )

    profile.instagram_url = data.get(
        "instagram_url",
        profile.instagram_url
    )

    profile.website_url = data.get(
        "website_url",
        profile.website_url
    )

    db.session.commit()

    return jsonify({
        "message": "Profile updated"
    })
# ============================================
# GET /api/artisans
# ============================================

@artisan_bp.route("", methods=["GET"])
def get_artisans():

    specialization = request.args.get("specialization")
    location = request.args.get("location")

    query = ArtisanProfile.query

    if specialization:
        query = query.filter(
            ArtisanProfile.specialization.ilike(
                f"%{specialization}%"
            )
        )

    if location:
        query = query.filter(
            ArtisanProfile.location.ilike(
                f"%{location}%"
            )
        )

    profiles = query.all()

    data = []

    for profile in profiles:

        user = User.query.get(profile.user_id)

        product_count = Product.query.filter_by(
            artisan_id=profile.user_id
        ).count()

        data.append({
            "id": profile.id,
            "user_id": profile.user_id,
            "name": user.full_name,
            "profile_image": user.profile_image,
            "bio": profile.bio,
            "location": profile.location,
            "specialization": profile.specialization,
            "years_experience": profile.years_experience,
            "verified": profile.verified,
            "product_count": product_count
        })

    return jsonify({
        "status": "success",
        "data": data
    })

# ============================================
# GET /api/artisans/<id>
# ============================================

@artisan_bp.route("/<int:artisan_id>", methods=["GET"])
def get_artisan(artisan_id):

    profile = ArtisanProfile.query.get(artisan_id)

    if not profile:
        return jsonify({
            "status": "error",
            "message": "Artisan not found"
        }), 404

    user = User.query.get(profile.user_id)

    stories = ArtisanStory.query.filter_by(
        artisan_id=user.id
    ).all()
    product_count = Product.query.filter_by(
        artisan_id=user.id
    ).count()

    return jsonify({
        "status": "success",
        "data": {
            "id": profile.id,
            "name": user.full_name,
            "email": user.email,
            "phone": user.phone,
            "profile_image": user.profile_image,
            "bio": profile.bio,
            "location": profile.location,
            "specialization": profile.specialization,
            "years_experience": profile.years_experience,
            "instagram_url": profile.instagram_url,
            "website_url": profile.website_url,
            "verified": profile.verified,
            "product_count": product_count,
            "stories": [
                {
                    "id": s.id,
                    "title": s.title,
                    "story": s.story,
                    "image_url": s.image_url
                }
                for s in stories
            ]
        }
    }), 200


@artisan_bp.route(
    "/<int:artisan_id>/products",
    methods=["GET"]
)
def get_artisan_products(
    artisan_id
):

    profile = ArtisanProfile.query.get(
        artisan_id
    )

    if not profile:

        return jsonify({
            "status": "error",
            "message": "Artisan not found"
        }), 404

    products = Product.query.filter_by(
        artisan_id=profile.user_id,
        is_active=True
    ).all()

    data = []

    for product in products:

        category = Category.query.get(
            product.category_id
        )

        data.append({

            "id": product.id,

            "name": product.name,

            "description":
                product.description,

            "price":
                product.price,

            "stock":
                product.stock,

            "image_url":
                product.image_url,

            "category_name":
                category.name
                if category else ""
        })

    return jsonify({
        "status": "success",
        "data": data
    })

# ============================================
# Error Handlers
# ============================================

@artisan_bp.errorhandler(404)
def not_found(error):
    return jsonify({'status': 'error', 'message': 'Resource not found'}), 404

@artisan_bp.errorhandler(500)
def server_error(error):
    return jsonify({'status': 'error', 'message': 'Server error'}), 500