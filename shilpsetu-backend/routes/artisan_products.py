from flask import Blueprint, jsonify, request

from models import (
    db,
    User,
    Product,
    Category
)

from utils.jwt_helper import verify_token

artisan_products_bp = Blueprint(
    "artisan_products",
    __name__,
    url_prefix="/api/artisan/products"
)


def get_current_user():

    auth = request.headers.get(
        "Authorization"
    )

    if not auth:
        return None

    try:
        token = auth.split(" ")[1]
        return verify_token(token)

    except:
        return None


# ==================================
# GET ALL PRODUCTS
# ==================================

@artisan_products_bp.route("/", methods=["GET"])
def get_products():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    user_id = payload["id"]

    products = (
        Product.query
        .filter_by(
            artisan_id=user_id
        )
        .order_by(
            Product.created_at.desc()
        )
        .all()
    )

    products_data = []

    for p in products:

        category = Category.query.get(
            p.category_id
        )

        products_data.append({
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "price": p.price,
            "stock": p.stock,
            "image_url": p.image_url,
            "is_active": p.is_active,
            "category_id": p.category_id,
            "category_name":
                category.name
                if category
                else "Uncategorized"
        })

    return jsonify({
        "success": True,
        "products": products_data
    })


# ==================================
# GET SINGLE PRODUCT
# ==================================

@artisan_products_bp.route(
    "/<int:product_id>",
    methods=["GET"]
)
def get_product(product_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    user_id = payload["id"]

    product = Product.query.filter_by(
        id=product_id,
        artisan_id=user_id
    ).first()

    if not product:
        return jsonify({
            "success": False,
            "message": "Product not found"
        }), 404

    category = Category.query.get(
    product.category_id
)

    return jsonify({
        "success": True,
        "product": {
            "id": product.id,
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "stock": product.stock,
            "image_url": product.image_url,
            "is_active": product.is_active,
            "category_id": product.category_id,
            "category_name":
                category.name
                if category
                else "Uncategorized"
        }
    })


# ==================================
# ADD PRODUCT
# ==================================

@artisan_products_bp.route(
    "/",
    methods=["POST"]
)
def add_product():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    user_id = payload["id"]

    data = request.get_json()

    product = Product(
        artisan_id=user_id,
        category_id=data.get("category_id"),
        name=data["name"],
        description=data.get(
            "description"
        ),
        price=data["price"],
        stock=data.get(
            "stock",
            0
        ),
        image_url=data.get(
            "image_url"
        ),
        is_active=True
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Product added"
    })


# ==================================
# UPDATE PRODUCT
# ==================================

@artisan_products_bp.route(
    "/<int:product_id>",
    methods=["PUT"]
)
def update_product(product_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    user_id = payload["id"]

    product = Product.query.filter_by(
        id=product_id,
        artisan_id=user_id
    ).first()

    if not product:
        return jsonify({
            "success": False
        }), 404

    data = request.get_json()

    product.name = data.get(
        "name",
        product.name
    )

    product.description = data.get(
        "description",
        product.description
    )

    product.price = data.get(
        "price",
        product.price
    )

    product.stock = data.get(
        "stock",
        product.stock
    )

    product.image_url = data.get(
        "image_url",
        product.image_url
    )

    product.category_id = data.get(
        "category_id",
        product.category_id
    )

    product.is_active = data.get(
        "is_active",
        product.is_active
    )

    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Product updated"
    })


# ==================================
# DELETE PRODUCT
# ==================================

@artisan_products_bp.route(
    "/<int:product_id>",
    methods=["DELETE"]
)
def delete_product(product_id):

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False
        }), 401

    user_id = payload["id"]

    product = Product.query.filter_by(
        id=product_id,
        artisan_id=user_id
    ).first()

    if not product:
        return jsonify({
            "success": False
        }), 404

    db.session.delete(product)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Deleted"
    })