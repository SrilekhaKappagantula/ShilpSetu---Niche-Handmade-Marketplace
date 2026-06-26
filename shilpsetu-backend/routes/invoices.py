# routes/invoices.py

from flask import Blueprint, jsonify

from models import (
    Order,
    OrderItem,
    Product,
    User,
    Address
)

invoices_bp = Blueprint(
    "invoices",
    __name__,
    url_prefix="/api/invoices"
)
@invoices_bp.route("/<int:order_id>", methods=["GET"])
def get_invoice(order_id):

    order = Order.query.get(order_id)

    if not order:
        return jsonify({
            "message": "Order not found"
        }), 404

    customer = User.query.get(
        order.customer_id
    )

    address = Address.query.get(
        order.address_id
    )

    order_items = OrderItem.query.filter_by(
        order_id=order.id
    ).all()

    items = []

    for item in order_items:

        product = Product.query.get(
            item.product_id
        )

        items.append({

            "product_name":
            product.name if product else "",

            "quantity":
            item.quantity,

            "price":
            item.price,

            "subtotal":
            item.quantity * item.price
        })

    return jsonify({

        "invoice_number":
        f"INV-{order.id:05d}",

        "order_id":
        order.id,

        "date":
        order.created_at.strftime(
            "%d-%m-%Y"
        ),

        "customer": {

            "name":
            customer.full_name,

            "email":
            customer.email,

            "phone":
            customer.phone
        },

        "shipping_address": {

            "full_address":
            address.full_address,

            "city":
            address.city,

            "state":
            address.state,

            "pincode":
            address.pincode
        },

        "items":
        items,

        "total_amount":
        order.total_amount,

        "payment_status":
        order.payment_status,

        "status":
        order.status
    })