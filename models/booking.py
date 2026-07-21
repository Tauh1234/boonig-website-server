from extensions import db


class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)

    booking_id = db.Column(db.String(20), unique=True, nullable=False)

    customer_name = db.Column(db.String(100), nullable=False)

    phone = db.Column(db.String(15), nullable=False)

    pickup_location = db.Column(db.String(255), nullable=False)

    drop_location = db.Column(db.String(255), nullable=False)

    journey_date = db.Column(db.Date, nullable=False)

    passengers = db.Column(db.Integer, nullable=False)

    seat_no = db.Column(db.String(20), nullable=False)

    advance_amount = db.Column(db.Float, default=100)

    # -----------------------------
    # Driver Details
    # -----------------------------
    driver_name = db.Column(db.String(100))

    driver_phone = db.Column(db.String(15))

    car_name = db.Column(db.String(100))

    car_number = db.Column(db.String(30))

    # -----------------------------
    # Journey Details
    # -----------------------------
    departure_time = db.Column(db.Time)

    # -----------------------------
    # Booking Status
    # -----------------------------
    status = db.Column(db.String(30), default="Pending")

    payment_status = db.Column(db.String(30), default="Pending")