from flask import Blueprint, jsonify, request

from models import (
    db,
    Wishlist,
    Product
)

from utils.jwt_helper import verify_token

wishlist_bp = Blueprint(
    "wishlist",
    __name__,
    url_prefix="/api/wishlist"
)


def get_current_user():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:
        return None

    try:
        token = auth_header.split(" ")[1]
        return verify_token(token)

    except:
        return None


# ==========================
# GET USER WISHLIST
# ==========================

@wishlist_bp.route("", methods=["GET"])
def get_wishlist():

    user = get_current_user()

    if not user:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    items = Wishlist.query.filter_by(
        user_id=user["id"]
    ).all()

    result = []

    for item in items:

        product = Product.query.get(
            item.product_id
        )

        if product:

            result.append({

                "id": product.id,

                "name": product.name,

                "price": product.price,

                "image_url": product.image_url,

                "stock": product.stock

            })

    return jsonify(result)


# ==========================
# ADD TO WISHLIST
# ==========================

@wishlist_bp.route(
    "/<int:product_id>",
    methods=["POST"]
)
def add_to_wishlist(product_id):

    user = get_current_user()

    if not user:

        return jsonify({
            "message": "Unauthorized"
        }), 401

    exists = Wishlist.query.filter_by(

        user_id=user["id"],

        product_id=product_id

    ).first()

    if exists:

        return jsonify({
            "message":
            "Already in wishlist"
        })

    item = Wishlist(

        user_id=user["id"],

        product_id=product_id

    )

    db.session.add(item)

    db.session.commit()

    return jsonify({
        "message":
        "Added to wishlist"
    })


# ==========================
# REMOVE
# ==========================

@wishlist_bp.route(
    "/<int:product_id>",
    methods=["DELETE"]
)
def remove_wishlist(product_id):

    user = get_current_user()

    if not user:

        return jsonify({
            "message":
            "Unauthorized"
        }), 401

    item = Wishlist.query.filter_by(

        user_id=user["id"],

        product_id=product_id

    ).first()

    if item:

        db.session.delete(item)

        db.session.commit()

    return jsonify({
        "message":
        "Removed"
    })