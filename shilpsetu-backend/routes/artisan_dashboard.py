from flask import Blueprint, jsonify, request
from sqlalchemy import func

from models import (
    db,
    User,
    Product,
    Order,
    OrderItem,
    Review,
    ArtisanProfile,
    ArtisanStory
)

from utils.jwt_helper import verify_token

artisan_dashboard_bp = Blueprint(
    "artisan_dashboard",
    __name__,
    url_prefix="/api/artisan/dashboard"
)


def get_current_user():
    auth = request.headers.get("Authorization")

    if not auth:
        return None

    try:
        token = auth.split(" ")[1]
        payload = verify_token(token)
        return payload

    except:
        return None


@artisan_dashboard_bp.route("/", methods=["GET"])
def get_dashboard():

    payload = get_current_user()

    if not payload:
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    user_id = payload["id"]

    artisan = User.query.get(user_id)

    if not artisan or artisan.role != "artisan":
        return jsonify({
            "success": False,
            "message": "Access denied"
        }), 403

    profile = ArtisanProfile.query.filter_by(
        user_id=user_id
    ).first()

    # ==========================
    # PRODUCTS
    # ==========================

    products = Product.query.filter_by(
        artisan_id=user_id
    ).order_by(
        Product.created_at.desc()
    ).all()

    products_data = [
        {
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "stock": p.stock,
            "image_url": p.image_url,
            "active": p.is_active
        }
        for p in products
    ]

    # ==========================
    # ORDERS
    # ==========================

    recent_orders = (
        db.session.query(
            Order,
            OrderItem,
            Product,
            User
        )
        .join(OrderItem, Order.id == OrderItem.order_id)
        .join(Product, Product.id == OrderItem.product_id)
        .join(User, User.id == Order.customer_id)
        .filter(Product.artisan_id == user_id)
        .order_by(Order.created_at.desc())
        .limit(10)
        .all()
    )

    orders_data = []

    revenue = 0

    for order, item, product, customer in recent_orders:

        revenue += item.price * item.quantity

        orders_data.append({
            "id": order.id,
            "customer": customer.full_name,
            "product": product.name,
            "quantity": item.quantity,
            "amount": item.price,
            "status": order.status
        })

    # ==========================
    # REVIEWS
    # ==========================

    recent_reviews = (
        db.session.query(
            Review,
            Product,
            User
        )
        .join(Product, Product.id == Review.product_id)
        .join(User, User.id == Review.customer_id)
        .filter(Product.artisan_id == user_id)
        .order_by(Review.created_at.desc())
        .limit(5)
        .all()
    )

    reviews_data = []

    for review, product, customer in recent_reviews:

        reviews_data.append({
            "customer": customer.full_name,
            "product": product.name,
            "rating": review.rating,
            "comment": review.comment
        })

    avg_rating = (
        db.session.query(func.avg(Review.rating))
        .join(Product, Product.id == Review.product_id)
        .filter(Product.artisan_id == user_id)
        .scalar()
    )

    return jsonify({

        "success": True,

        "artisan": {
            "name": artisan.full_name,
            "email": artisan.email,
            "profile_image": artisan.profile_image,
            "specialization":
                profile.specialization if profile else "",
            "location":
                profile.location if profile else ""
        },

        "stats": {
            "products": len(products_data),
            "orders": len(orders_data),
            "revenue": revenue,
            "rating": round(avg_rating or 0, 1),
            "stories": ArtisanStory.query.filter_by(
                artisan_id=user_id
            ).count()
        },

        "products": products_data,
        "orders": orders_data,
        "reviews": reviews_data
    })