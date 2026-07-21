from extensions import db

class Car(db.Model):
    __tablename__ = "cars"

    id = db.Column(db.Integer, primary_key=True)

    car_name = db.Column(db.String(100), nullable=False)

    car_number = db.Column(db.String(50), nullable=False)

    total_seats = db.Column(db.Integer, default=6)

    status = db.Column(db.String(30), default="Available")