from flask import Blueprint, jsonify, request
from utils.jwt_helper import verify_token

from models import (
    db,
    Cart,
    Product,
    Order,
    OrderItem,
    Address
)

orders_bp = Blueprint("orders", __name__, url_prefix="/api/orders")

def get_current_user_id():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:
        return None

    token = auth_header.split(" ")[1]

    payload = verify_token(token)

    if not payload:
        return None

    return payload["id"]

@orders_bp.route("/checkout", methods=["GET"])
def checkout():

    user_id = get_current_user_id()

    if not user_id:
        return jsonify({
            "message": "Invalid token"
        }), 401

    cart_items = Cart.query.filter_by(
        user_id=user_id
    ).all()

    addresses = Address.query.filter_by(
        user_id=user_id
    ).all()

    items = []
    total = 0

    for item in cart_items:

        product = Product.query.get(
            item.product_id
        )

        subtotal = (
            product.price *
            item.quantity
        )

        total += subtotal

        items.append({
            "product_id": product.id,
            "name": product.name,
            "price": product.price,
            "quantity": item.quantity,
            "subtotal": subtotal
        })

    return jsonify({
        "items": items,
        "total_amount": total,
        "addresses": [
            {
                "id": a.id,
                "full_address": a.full_address
            }
            for a in addresses
        ]
    })

@orders_bp.route("/place", methods=["POST"])
def place_order():

    user_id = get_current_user_id()

    data = request.get_json()

    address_id = data.get("address_id")

    cart_items = Cart.query.filter_by(
        user_id=user_id
    ).all()

    if not cart_items:
        return jsonify({
            "error": "Cart is empty"
        }), 400

    total_amount = 0

    for item in cart_items:

        product = Product.query.get(item.product_id)

        if product.stock < item.quantity:
            return jsonify({
                "error": f"{product.name} out of stock"
            }), 400

        total_amount += product.price * item.quantity

    order = Order(
        customer_id=user_id,
        address_id=address_id,
        total_amount=total_amount,
        payment_status="Pending",
        status="Placed"
    )

    db.session.add(order)
    db.session.flush()

    for item in cart_items:

        product = Product.query.get(item.product_id)

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            artisan_id=product.artisan_id,
            quantity=item.quantity,
            price=product.price
        )

        db.session.add(order_item)

        product.stock -= item.quantity

    Cart.query.filter_by(
        user_id=user_id
    ).delete()

    db.session.commit()

    return jsonify({
        "message": "Order placed successfully",
        "order_id": order.id
    }), 201

@orders_bp.route("", methods=["GET"])
def my_orders():

    user_id = get_current_user_id()

    orders = Order.query.filter_by(
        customer_id=user_id
    ).order_by(
        Order.created_at.desc()
    ).all()

    return jsonify([
        {
            "id": order.id,
            "total_amount": order.total_amount,
            "status": order.status,
            "payment_status": order.payment_status,
            "created_at": order.created_at
        }
        for order in orders
    ])

@orders_bp.route("/<int:order_id>", methods=["GET"])
def order_details(order_id):

    order = Order.query.get_or_404(order_id)

    items = OrderItem.query.filter_by(
        order_id=order.id
    ).all()

    return jsonify({
        "order_id": order.id,
        "status": order.status,
        "payment_status": order.payment_status,
        "total_amount": order.total_amount,
        "items": [
            {
                "product_id": i.product_id,
                "quantity": i.quantity,
                "price": i.price
            }
            for i in items
        ]
    })