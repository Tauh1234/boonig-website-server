from extensions import db
from datetime import datetime


class Review(db.Model):

    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True)

    customer_name = db.Column(db.String(100), nullable=False)

    phone = db.Column(db.String(20), nullable=False)

    rating = db.Column(db.Integer, nullable=False)

    review = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )