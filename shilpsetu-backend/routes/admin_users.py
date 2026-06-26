# routes/admin_users.py

from flask import Blueprint, jsonify,request
from models import db,User
from utils.jwt_helper import verify_token

admin_users_bp = Blueprint(
    "admin_users",
    __name__,
    url_prefix="/api/admin/users"
)

def get_current_user():

    auth = request.headers.get(
        "Authorization"
    )

    if not auth:
        return None

    try:
        token = auth.split(" ")[1]
        return verify_token(token)
    except:
        return None

@admin_users_bp.route("/", methods=["GET"])
def get_users():

    users = User.query.order_by(
        User.created_at.desc()
    ).all()

    return jsonify([
        {
            "id": u.id,
            "name": u.full_name,
            "email": u.email,
            "phone": u.phone,
            "role": u.role,
            "active": u.is_active
        }
        for u in users
    ])

@admin_users_bp.route(
    "/<int:user_id>/toggle",
    methods=["PUT"]
)
def toggle_user(user_id):

    current_user = get_current_user()

    user = User.query.get_or_404(
        user_id
    )

    if current_user["id"] == user.id:
        return jsonify({
            "message":
            "You cannot deactivate yourself"
        }), 400

    user.is_active = (
        not user.is_active
    )

    db.session.commit()

    return jsonify({
        "message": "Updated"
    })