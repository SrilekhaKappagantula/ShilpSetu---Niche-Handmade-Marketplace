from flask import Blueprint, jsonify, request
from models import db, Order, OrderItem, Product
from utils.jwt_helper import verify_token

artisan_orders_bp = Blueprint(
    "artisan_orders",
    __name__,
    url_prefix="/api/artisan"
)


def get_current_artisan():
    auth = request.headers.get("Authorization")

    if not auth:
        return None

    try:
        token = auth.split(" ")[1]
    except:
        return None

    payload = verify_token(token)

    if not payload:
        return None

    return payload

@artisan_orders_bp.route("/orders", methods=["GET"])
def get_orders():

    user = get_current_artisan()

    if not user:
        return jsonify({"message": "Unauthorized"}), 401

    artisan_id = user["id"]

    order_items = OrderItem.query.filter_by(
        artisan_id=artisan_id
    ).all()

    order_ids = list(
        set([item.order_id for item in order_items])
    )

    orders = Order.query.filter(
        Order.id.in_(order_ids)
    ).order_by(
        Order.created_at.desc()
    ).all()

    data = []

    for order in orders:

        artisan_items = OrderItem.query.filter_by(
            order_id=order.id,
            artisan_id=artisan_id
        ).all()

        data.append({
            "id": order.id,
            "status": order.status,
            "payment_status": order.payment_status,
            "total_amount": order.total_amount,
            "created_at": order.created_at.strftime("%d %b %Y"),
            "items_count": len(artisan_items)
        })

    token = request.headers.get("Authorization")

    print("AUTH HEADER:", token)

    user = verify_token(token)

    print("USER:", user)
    return jsonify(data)

@artisan_orders_bp.route("/orders/<int:order_id>")
def order_details(order_id):

    user = get_current_artisan()

    if not user:
        return jsonify({"message": "Unauthorized"}), 401

    artisan_id = user["id"]

    order = Order.query.get_or_404(order_id)

    items = OrderItem.query.filter_by(
        order_id=order.id,
        artisan_id=artisan_id
    ).all()

    result_items = []

    for item in items:

        product = Product.query.get(item.product_id)

        result_items.append({
            "product_name": product.name,
            "price": item.price,
            "quantity": item.quantity,
            "subtotal": item.price * item.quantity
        })

    return jsonify({
        "id": order.id,
        "status": order.status,
        "payment_status": order.payment_status,
        "total_amount": order.total_amount,
        "items": result_items
    })

@artisan_orders_bp.route(
    "/orders/<int:order_id>/status",
    methods=["PUT"]
)
def update_status(order_id):

    user = get_current_artisan()

    if not user:
        return jsonify({"message": "Unauthorized"}), 401

    data = request.get_json()

    status = data.get("status")

    order = Order.query.get_or_404(order_id)

    order.status = status

    db.session.commit()

    return jsonify({
        "message": "Status updated"
    })

@artisan_orders_bp.route("/debug")
def debug():

    items = OrderItem.query.all()

    return jsonify([
        {
            "id": i.id,
            "order_id": i.order_id,
            "product_id": i.product_id,
            "artisan_id": i.artisan_id
        }
        for i in items
    ])