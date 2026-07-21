from flask import Blueprint, request, jsonify
from extensions import db
from models.driver import Driver

driver_bp = Blueprint("driver", __name__)


# -------------------------
# ADD DRIVER
# -------------------------
@driver_bp.route("/api/drivers", methods=["POST"])
def add_driver():

    data = request.json

    driver = Driver(
        driver_name=data["driver_name"],
        driver_phone=data["driver_phone"],
        license_no=data["license_no"]
    )

    db.session.add(driver)
    db.session.commit()

    return jsonify({
        "message": "Driver Added Successfully"
    })


# -------------------------
# GET ALL DRIVERS
# -------------------------
@driver_bp.route("/api/drivers", methods=["GET"])
def get_drivers():

    drivers = Driver.query.all()

    result = []

    for driver in drivers:

        result.append({
            "id": driver.id,
            "driver_name": driver.driver_name,
            "driver_phone": driver.driver_phone,
            "license_no": driver.license_no,
            "status": driver.status
        })

    return jsonify(result)