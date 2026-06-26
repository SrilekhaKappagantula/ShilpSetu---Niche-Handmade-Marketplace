# routes/categories.py

from flask import Blueprint, jsonify

from models import Category, Product

categories_bp = Blueprint(
    "categories",
    __name__,
    url_prefix="/api/categories"
)

@categories_bp.route("/", methods=["GET"])
def get_categories():

    categories = Category.query.all()

    result = []

    for c in categories:

        product_count = Product.query.filter_by(
            category_id=c.id,
            is_active=True
        ).count()

        result.append({
            "id": c.id,
            "name": c.name,
            "image_url": c.image_url,
            "product_count": product_count
        })

    return jsonify(result)