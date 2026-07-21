from flask import Blueprint, request, jsonify
from extensions import db
from models.review import Review

review_bp = Blueprint("review", __name__)


# -------------------------------
# ADD REVIEW
# -------------------------------
@review_bp.route("/api/reviews", methods=["POST"])
def add_review():

    data = request.json

    review = Review(

        customer_name=data["customer_name"],

        phone=data["phone"],

        rating=data["rating"],

        review=data["review"]

    )

    db.session.add(review)

    db.session.commit()

    return jsonify({
        "message": "Review Submitted Successfully"
    })


# -------------------------------
# GET ALL REVIEWS
# -------------------------------
@review_bp.route("/api/reviews", methods=["GET"])
def get_reviews():

    reviews = Review.query.order_by(
        Review.created_at.desc()
    ).all()

    result = []

    for r in reviews:

        result.append({

            "id": r.id,

            "customer_name": r.customer_name,

            "phone": r.phone,

            "rating": r.rating,

            "review": r.review,

            "created_at": str(r.created_at)

        })

    return jsonify(result)