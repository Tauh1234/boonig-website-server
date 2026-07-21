from extensions import db

class Driver(db.Model):
    __tablename__ = "drivers"

    id = db.Column(db.Integer, primary_key=True)

    driver_name = db.Column(db.String(100), nullable=False)

    driver_phone = db.Column(db.String(20), nullable=False)

    license_no = db.Column(db.String(100))

    status = db.Column(db.String(30), default="Available")