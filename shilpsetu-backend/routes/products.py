from flask import Blueprint, jsonify, request

from models import (
    Product,
    Category,
    User
)

products_bp = Blueprint(
    "products",
    __name__,
    url_prefix="/api/products"
)

# ==================================
# GET ALL PRODUCTS
# ==================================

@products_bp.route("/", methods=["GET"])
def get_products():

    category_id = request.args.get(
        "category_id"
    )

    search = request.args.get(
        "search",
        ""
    )

    query = Product.query.filter_by(
        is_active=True
    )

    if category_id:

        query = query.filter_by(
            category_id=category_id
        )

    if search:

        query = query.filter(
            Product.name.ilike(
                f"%{search}%"
            )
        )

    products = query.order_by(
        Product.created_at.desc()
    ).all()

    result = []

    for product in products:

        category = Category.query.get(
            product.category_id
        )

        artisan = User.query.get(
            product.artisan_id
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

            "category_id":
            product.category_id,

            "category_name":
            category.name if category else "",

            "artisan_name":
            artisan.full_name if artisan else ""
        })

    return jsonify(result)

# ==================================
# GET SINGLE PRODUCT BY ID
# ==================================


@products_bp.route("/<int:product_id>", methods=["GET"])
def get_product(product_id):

    product = Product.query.filter_by(
        id=product_id,
        is_active=True
    ).first()

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    category = Category.query.get(
        product.category_id
    )

    artisan = User.query.get(
        product.artisan_id
    )

    result = {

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

        # ProductDetailPage expects product.category
        "category":
        category.name if category else "",

        # Default values until reviews are implemented
        "rating": 0,

        "review_count": 0,

        "artisan": {

            "id":
            artisan.id if artisan else None,

            "full_name":
            artisan.full_name if artisan else "Unknown Artisan",

            "profile_image":
            getattr(
                artisan,
                "profile_image",
                None
            ) if artisan else None,

            "specialization":
            getattr(
                artisan,
                "specialization",
                ""
            ) if artisan else "",

            "verified":
            getattr(
                artisan,
                "verified",
                False
            ) if artisan else False
        }
    }

    return jsonify(result), 200