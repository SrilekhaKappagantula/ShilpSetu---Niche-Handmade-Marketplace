from flask import (
    Blueprint,
    jsonify,
    request
)

from models import (
    db,
    Category
)

admin_categories_bp = Blueprint(
    "admin_categories",
    __name__,
    url_prefix="/api/admin/categories"
)

# ==================================
# GET ALL CATEGORIES
# ==================================

@admin_categories_bp.route(
    "/",
    methods=["GET"]
)
def get_categories():

    categories = (
        Category.query
        .order_by(Category.name)
        .all()
    )

    return jsonify([
        {
            "id": c.id,
            "name": c.name,
            "image_url": c.image_url
        }
        for c in categories
    ])


# ==================================
# ADD CATEGORY
# ==================================

@admin_categories_bp.route(
    "/",
    methods=["POST"]
)
def add_category():

    data = request.get_json()

    name = data.get("name")
    image_url = data.get("image_url")

    if not name:

        return jsonify({
            "success": False,
            "message":
            "Category name required"
        }), 400

    existing = (
        Category.query
        .filter_by(name=name)
        .first()
    )

    if existing:

        return jsonify({
            "success": False,
            "message":
            "Category already exists"
        }), 400

    category = Category(
        name=name,
        image_url=image_url
    )

    db.session.add(category)
    db.session.commit()

    return jsonify({
        "success": True,
        "message":
        "Category added successfully"
    })


# ==================================
# DELETE CATEGORY
# ==================================

@admin_categories_bp.route(
    "/<int:category_id>",
    methods=["DELETE"]
)
def delete_category(category_id):

    category = (
        Category.query
        .get_or_404(category_id)
    )

    db.session.delete(category)

    db.session.commit()

    return jsonify({
        "success": True,
        "message":
        "Category deleted"
    })