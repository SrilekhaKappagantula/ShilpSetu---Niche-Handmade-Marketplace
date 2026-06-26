from flask import Blueprint, request, jsonify

from models import (
    db,
    Cart,
    Product
)

from utils.jwt_helper import verify_token

cart_bp = Blueprint(
    "cart",
    __name__,
    url_prefix="/api/cart"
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

@cart_bp.route("", methods=["POST"])
def add_to_cart():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    user_id = payload["id"]

    data = request.get_json()

    product_id = data.get("product_id")

    quantity = data.get("quantity", 1)

    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    existing = Cart.query.filter_by(
        user_id=user_id,
        product_id=product_id
    ).first()

    if existing:

        existing.quantity += quantity

    else:

        cart_item = Cart(
            user_id=user_id,
            product_id=product_id,
            quantity=quantity
        )

        db.session.add(cart_item)

    db.session.commit()

    return jsonify({
        "message": "Added to cart"
    })

@cart_bp.route("", methods=["GET"])
def get_cart():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    user_id = payload["id"]

    items = Cart.query.filter_by(
        user_id=user_id
    ).all()

    result = []

    total = 0

    for item in items:

        product = Product.query.get(
            item.product_id
        )

        subtotal = (
            product.price *
            item.quantity
        )

        total += subtotal

        result.append({

            "cart_id": item.id,

            "quantity": item.quantity,

            "subtotal": subtotal,

            "product": {

                "id": product.id,
                "name": product.name,
                "price": product.price,
                "image_url": product.image_url,
                "stock": product.stock

            }
        })

    return jsonify({

        "items": result,

        "total": total

    })

@cart_bp.route("/<int:cart_id>", methods=["PUT"])
def update_cart(cart_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    item = Cart.query.get(cart_id)

    if not item:
        return jsonify({
            "message": "Cart item not found"
        }), 404

    quantity = request.json.get(
        "quantity"
    )

    item.quantity = quantity

    db.session.commit()

    return jsonify({
        "message": "Updated"
    })

@cart_bp.route("/<int:cart_id>", methods=["DELETE"])
def remove_item(cart_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    item = Cart.query.get(cart_id)

    if not item:
        return jsonify({
            "message": "Not found"
        }), 404

    db.session.delete(item)

    db.session.commit()

    return jsonify({
        "message": "Removed"
    })

@cart_bp.route("/count", methods=["GET"])
def cart_count():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "count": 0
        })

    count = Cart.query.filter_by(
        user_id=payload["id"]
    ).count()

    return jsonify({
        "count": count
    })