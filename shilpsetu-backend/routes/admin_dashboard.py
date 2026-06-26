from flask import Blueprint, jsonify, request

from models import (
    User,
    Product,
    Order,
    Category,
    Review
)

from utils.jwt_helper import verify_token

admin_dashboard_bp = Blueprint(
    "admin_dashboard",
    __name__,
    url_prefix="/api/admin"
)


def get_current_admin():

    auth = request.headers.get(
        "Authorization"
    )

    if not auth:
        return None

    token = auth.split(" ")[1]

    payload = verify_token(token)

    if not payload:
        return None

    if payload["role"] != "admin":
        return None

    return payload


@admin_dashboard_bp.route("/dashboard", methods=["GET"])
def dashboard():

    admin = get_current_admin()

    if not admin:
        return jsonify({
            "message": "Unauthorized"
        }), 401

    total_users = User.query.count()

    total_artisans = User.query.filter_by(
        role="artisan"
    ).count()

    total_buyers = User.query.filter_by(
        role="buyer"
    ).count()

    total_products = Product.query.count()

    total_orders = Order.query.count()

    total_categories = Category.query.count()

    total_reviews = Review.query.count()

    recent_products = (
        Product.query
        .order_by(Product.created_at.desc())
        .limit(6)
        .all()
    )

    recent_orders = (
        Order.query
        .order_by(Order.created_at.desc())
        .limit(5)
        .all()
    )

    return jsonify({

        "stats": {

            "users":
            total_users,

            "artisans":
            total_artisans,

            "buyers":
            total_buyers,

            "products":
            total_products,

            "orders":
            total_orders,

            "categories":
            total_categories,

            "reviews":
            total_reviews

        },

        "recent_products": [

            {
                "id": p.id,
                "name": p.name,
                "price": p.price,
                "stock": p.stock,
                "image_url": p.image_url
            }

            for p in recent_products

        ],

        "recent_orders": [

            {
                "id": o.id,
                "status": o.status,
                "payment_status":
                o.payment_status,

                "total_amount":
                o.total_amount,

                "created_at":
                str(o.created_at)
            }

            for o in recent_orders

        ]

    })