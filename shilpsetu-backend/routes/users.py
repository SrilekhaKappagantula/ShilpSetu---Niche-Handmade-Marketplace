from flask import Blueprint, request, jsonify

from models import (
    db,
    User,
    Address,
    Wishlist,
    Address,
    Order
)

from utils.jwt_helper import verify_token

users_bp = Blueprint(
    "users",
    __name__,
    url_prefix="/api/users"
)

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

@users_bp.route("/me", methods=["GET"])
def get_my_profile():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    user = User.query.get(payload["id"])

    addresses = Address.query.filter_by(
        user_id=user.id
    ).count()

    wishlist_count = Wishlist.query.filter_by(
        user_id=user.id
    ).count()

    order_count = Order.query.filter_by(
        customer_id=user.id
    ).count()

    return jsonify({

        "id": user.id,
        "full_name": user.full_name,
        "email": user.email,
        "phone": user.phone,
        "profile_image": user.profile_image,
        "role": user.role,

        "stats": {
            "addresses": addresses,
            "wishlist": wishlist_count,
            "orders": order_count
        }
    })

@users_bp.route("/me", methods=["PUT"])
def update_my_profile():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    user = User.query.get(payload["id"])

    data = request.get_json()

    user.full_name = data.get(
        "full_name",
        user.full_name
    )

    user.phone = data.get(
        "phone",
        user.phone
    )

    db.session.commit()

    return jsonify({
        "message": "Profile updated"
    })

#Addresses
@users_bp.route("/addresses", methods=["GET"])
def get_addresses():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    addresses = Address.query.filter_by(
        user_id=payload["id"]
    ).all()

    return jsonify([
        {
            "id": address.id,
            "full_address": address.full_address,
            "city": address.city,
            "state": address.state,
            "pincode": address.pincode,
            "country": address.country
        }
        for address in addresses
    ])

@users_bp.route("/addresses", methods=["POST"])
def add_address():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    data = request.get_json()

    address = Address(
        user_id=payload["id"],
        full_address=data.get("full_address"),
        city=data.get("city"),
        state=data.get("state"),
        pincode=data.get("pincode"),
        country=data.get("country", "India")
    )

    db.session.add(address)
    db.session.commit()

    return jsonify({
        "message": "Address added successfully"
    }), 201

@users_bp.route("/addresses/<int:address_id>", methods=["PUT"])
def update_address(address_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    address = Address.query.filter_by(
        id=address_id,
        user_id=payload["id"]
    ).first()

    if not address:
        return jsonify({
            "message": "Address not found"
        }), 404

    data = request.get_json()

    address.full_address = data.get(
        "full_address",
        address.full_address
    )

    address.city = data.get(
        "city",
        address.city
    )

    address.state = data.get(
        "state",
        address.state
    )

    address.pincode = data.get(
        "pincode",
        address.pincode
    )

    address.country = data.get(
        "country",
        address.country
    )

    db.session.commit()

    return jsonify({
        "message": "Address updated"
    })

@users_bp.route("/addresses/<int:address_id>", methods=["DELETE"])
def delete_address(address_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Invalid token"
        }), 401

    address = Address.query.filter_by(
        id=address_id,
        user_id=payload["id"]
    ).first()

    if not address:
        return jsonify({
            "message": "Address not found"
        }), 404

    db.session.delete(address)
    db.session.commit()

    return jsonify({
        "message": "Address deleted"
    })

@users_bp.route(
    "/artisans/count",
    methods=["GET"]
)
def artisan_count():

    count = User.query.filter_by(
        role="artisan",
        is_active=True
    ).count()

    return jsonify({
        "count": count
    })