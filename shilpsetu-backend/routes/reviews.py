from flask import Blueprint, jsonify, request
from sqlalchemy import func

from models import (
    db,
    Review,
    User
)

from utils.jwt_helper import verify_token

reviews_bp = Blueprint(
    "reviews",
    __name__,
    url_prefix="/api/reviews"
)


# =====================================
# HELPER
# =====================================

def get_current_user():

    auth_header = request.headers.get(
        "Authorization"
    )

    if not auth_header:
        return None

    try:

        token = auth_header.split(
            " "
        )[1]

    except:

        return None

    return verify_token(token)


# =====================================
# GET REVIEWS OF PRODUCT
# =====================================

@reviews_bp.route(
    "/product/<int:product_id>",
    methods=["GET"]
)
def get_product_reviews(product_id):

    reviews = Review.query.filter_by(
        product_id=product_id
    ).order_by(
        Review.created_at.desc()
    ).all()

    result = []

    for review in reviews:

        customer = User.query.get(
            review.customer_id
        )

        result.append({

            "id":
            review.id,

            "rating":
            review.rating,

            "comment":
            review.comment,

            "customer_name":
            customer.full_name
            if customer else "Anonymous",

            "created_at":
            review.created_at.strftime(
                "%d %b %Y"
            )

        })

    return jsonify(result)


# =====================================
# ADD REVIEW
# =====================================

@reviews_bp.route(
    "/",
    methods=["POST"]
)
def add_review():

    try:

        user = get_current_user()

        if not user:

            return jsonify({
                "message":
                "Unauthorized"
            }), 401

        data = request.get_json()

        product_id = data.get(
            "product_id"
        )

        rating = data.get(
            "rating"
        )

        comment = data.get(
            "comment",
            ""
        )

        if not product_id:

            return jsonify({
                "message":
                "Product ID is required"
            }), 400

        if not rating:

            return jsonify({
                "message":
                "Rating is required"
            }), 400

        review = Review(

            customer_id=
            user["id"],

            product_id=
            product_id,

            rating=
            int(rating),

            comment=
            comment

        )

        db.session.add(
            review
        )

        db.session.commit()

        return jsonify({

            "message":
            "Review submitted successfully"

        }), 201

    except Exception as e:

        db.session.rollback()

        print(
            "Review Error:",
            str(e)
        )

        return jsonify({

            "message":
            str(e)

        }), 500


# =====================================
# REVIEW SUMMARY
# =====================================

@reviews_bp.route(
    "/summary/<int:product_id>",
    methods=["GET"]
)
def review_summary(product_id):

    avg_rating = db.session.query(
        func.avg(
            Review.rating
        )
    ).filter_by(
        product_id=product_id
    ).scalar()

    review_count = Review.query.filter_by(
        product_id=product_id
    ).count()

    return jsonify({

        "rating":
        round(avg_rating, 1)
        if avg_rating else 0,

        "review_count":
        review_count

    })

# =====================================
# HOMEPAGE REVIEWS
# =====================================

@reviews_bp.route(
    "/",
    methods=["GET"]
)
def get_homepage_reviews():

    reviews = (
        Review.query
        .order_by(
            Review.created_at.desc()
        )
        .limit(6)
        .all()
    )

    result = []

    for review in reviews:

        customer = User.query.get(
            review.customer_id
        )

        result.append({

            "id":
            review.id,

            "rating":
            review.rating,

            "comment":
            review.comment,

            "user_name":
            customer.full_name
            if customer else "Anonymous",

            "profile_image":
            customer.profile_image
            if customer else None

        })

    return jsonify(result)


@reviews_bp.route(
    "/average-rating",
    methods=["GET"]
)
def average_rating():

    avg_rating = db.session.query(
        func.avg(Review.rating)
    ).scalar()

    return jsonify({
        "average_rating":
        round(avg_rating, 1)
        if avg_rating else 0
    })