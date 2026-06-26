from flask import (
    Blueprint,
    jsonify,
    request
)

from models import (
    Order,
    User
)

from utils.jwt_helper import (
    verify_token
)

admin_orders_bp = Blueprint(
    "admin_orders",
    __name__,
    url_prefix="/api/admin/orders"
)

# ==================================
# ADMIN AUTH
# ==================================

def get_admin():

    auth = request.headers.get(
        "Authorization"
    )

    if not auth:
        return None

    try:

        token = auth.split(" ")[1]

        payload = verify_token(token)

        if not payload:
            return None

        if payload.get("role") != "admin":
            return None

        return payload

    except Exception:
        return None


# ==================================
# GET ALL ORDERS
# ==================================

@admin_orders_bp.route(
    "/",
    methods=["GET"]
)
def get_orders():

    admin = get_admin()

    if not admin:
        return jsonify({
            "message":
            "Unauthorized"
        }), 401

    orders = (
        Order.query
        .order_by(
            Order.created_at.desc()
        )
        .all()
    )

    result = []

    for order in orders:

        customer = User.query.get(
            order.customer_id
        )

        result.append({

            "id":
            order.id,

            "customer":
            customer.full_name
            if customer
            else "Unknown",

            "status":
            order.status,

            "payment_status":
            order.payment_status,

            "total":
            order.total_amount,

            "created_at":
            str(order.created_at)
        })

    return jsonify(result)


# ==================================
# DASHBOARD STATS
# ==================================

@admin_orders_bp.route(
    "/stats",
    methods=["GET"]
)
def order_stats():

    admin = get_admin()

    if not admin:
        return jsonify({
            "message":
            "Unauthorized"
        }), 401

    orders = Order.query.all()

    return jsonify({

        "total_orders":
        len(orders),

        "placed":
        len([
            o for o in orders
            if o.status == "Placed"
        ]),

        "delivered":
        len([
            o for o in orders
            if o.status == "Delivered"
        ]),

        "revenue":
        sum([
            o.total_amount
            for o in orders
        ])
    })