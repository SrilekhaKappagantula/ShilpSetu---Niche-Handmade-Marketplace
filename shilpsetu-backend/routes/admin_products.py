from flask import (
    Blueprint,
    jsonify,
    request
)

from models import (
    db,
    Product,
    User,
    Category
)

from utils.jwt_helper import (
    verify_token
)

admin_products_bp = Blueprint(
    "admin_products",
    __name__,
    url_prefix="/api/admin/products"
)

# ==================================
# ADMIN AUTH
# ==================================

def get_admin():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:
        return None

    try:

        token = auth_header.split(" ")[1]

        payload = verify_token(token)

        if not payload:
            return None

        if payload.get("role") != "admin":
            return None

        return payload

    except Exception:
        return None


# ==================================
# GET ALL PRODUCTS
# ==================================

@admin_products_bp.route(
    "/",
    methods=["GET"]
)
def get_products():

    admin = get_admin()

    if not admin:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    products = (
        Product.query
        .order_by(
            Product.created_at.desc()
        )
        .all()
    )

    result = []

    for product in products:

        artisan = User.query.get(
            product.artisan_id
        )

        category = Category.query.get(
            product.category_id
        )

        result.append({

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

            "is_active":
            product.is_active,

            "artisan_id":
            product.artisan_id,

            "artisan_name":
            artisan.full_name
            if artisan else "Unknown",

            "category_id":
            product.category_id,

            "category":
            category.name
            if category else "N/A",

            "created_at":
            str(product.created_at)
        })

    return jsonify(result)


# ==================================
# GET SINGLE PRODUCT
# ==================================

@admin_products_bp.route(
    "/<int:product_id>",
    methods=["GET"]
)
def get_product(product_id):

    admin = get_admin()

    if not admin:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    product = Product.query.get_or_404(
        product_id
    )

    artisan = User.query.get(
        product.artisan_id
    )

    category = Category.query.get(
        product.category_id
    )

    return jsonify({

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

        "is_active":
        product.is_active,

        "artisan_id":
        product.artisan_id,

        "artisan_name":
        artisan.full_name
        if artisan else "Unknown",

        "category_id":
        product.category_id,

        "category":
        category.name
        if category else "N/A",

        "created_at":
        str(product.created_at)
    })


# ==================================
# TOGGLE PRODUCT STATUS
# ==================================

@admin_products_bp.route(
    "/<int:product_id>/toggle",
    methods=["PUT"]
)
def toggle_product(product_id):

    admin = get_admin()

    if not admin:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    product = Product.query.get_or_404(
        product_id
    )

    product.is_active = (
        not product.is_active
    )

    db.session.commit()

    return jsonify({

        "success": True,

        "message":
        "Product status updated",

        "is_active":
        product.is_active
    })


# ==================================
# DELETE PRODUCT
# ==================================

@admin_products_bp.route(
    "/<int:product_id>",
    methods=["DELETE"]
)
def delete_product(product_id):

    admin = get_admin()

    if not admin:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    product = Product.query.get_or_404(
        product_id
    )

    db.session.delete(product)

    db.session.commit()

    return jsonify({

        "success": True,

        "message":
        "Product deleted successfully"
    })


# ==================================
# ADMIN DASHBOARD STATS
# ==================================

@admin_products_bp.route(
    "/stats",
    methods=["GET"]
)
def product_stats():

    admin = get_admin()

    if not admin:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    total_products = Product.query.count()

    active_products = Product.query.filter_by(
        is_active=True
    ).count()

    inactive_products = Product.query.filter_by(
        is_active=False
    ).count()

    return jsonify({

        "total_products":
        total_products,

        "active_products":
        active_products,

        "inactive_products":
        inactive_products
    })