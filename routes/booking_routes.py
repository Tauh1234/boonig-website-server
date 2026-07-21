from flask import Blueprint, request, jsonify
from extensions import db
from models.booking import Booking
from datetime import datetime
import random
from flask import request, jsonify

booking_bp = Blueprint("booking", __name__)


# ---------------------------------
# CREATE BOOKING
# ---------------------------------
@booking_bp.route("/api/bookings", methods=["POST"])
def create_booking():

    data = request.json

    booking = Booking(
        booking_id=f"BK{random.randint(1000,9999)}",
        customer_name=data["customer_name"],
        phone=data["phone"],
        pickup_location=data["pickup_location"],
        drop_location=data["drop_location"],
        journey_date=datetime.strptime(
            data["journey_date"],
            "%Y-%m-%d"
        ).date(),
        passengers=data["passengers"],
        seat_no=data["seat_no"],
        advance_amount=100
    )

    db.session.add(booking)
    db.session.commit()

    return jsonify({
        "message": "Booking Successful",
        "booking_id": booking.booking_id
    }), 201


# ---------------------------------
# GET ALL BOOKINGS
# ---------------------------------
@booking_bp.route("/api/bookings", methods=["GET"])
def get_bookings():

    bookings = Booking.query.all()

    result = []

    for booking in bookings:

        result.append({

            "booking_id": booking.booking_id,
            "customer_name": booking.customer_name,
            "phone": booking.phone,
            "pickup_location": booking.pickup_location,
            "drop_location": booking.drop_location,
            "journey_date": str(booking.journey_date),
            "passengers": booking.passengers,
            "seat_no": booking.seat_no,

            "driver_name": booking.driver_name,
            "driver_phone": booking.driver_phone,
            "car_name": booking.car_name,
            "car_number": booking.car_number,

            "departure_time": str(booking.departure_time)
            if booking.departure_time else "",

            "status": booking.status,
            "payment_status": booking.payment_status

        })

    return jsonify(result)

# ---------------------------------
# CONFIRM BOOKING
# ---------------------------------
@booking_bp.route("/api/bookings/<booking_id>/confirm", methods=["PUT"])
def confirm_booking(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    booking.status = "Confirmed"

    db.session.commit()

    return jsonify({
        "message": "Booking Confirmed Successfully"
    })


# ---------------------------------
# CANCEL BOOKING
# ---------------------------------
@booking_bp.route("/api/bookings/<booking_id>/cancel", methods=["PUT"])
def cancel_booking(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    booking.status = "Cancelled"

    db.session.commit()

    return jsonify({
        "message": "Booking Cancelled Successfully"
    })
# ---------------------------------
# COMPLETE BOOKING
# ---------------------------------

@booking_bp.route("/api/bookings/<booking_id>/complete", methods=["PUT"])
def complete_booking(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    booking.status = "Completed"

    db.session.commit()

    return jsonify({
        "message": "Journey Completed Successfully"
    })

# ---------------------------------
# ASSIGN DRIVER + CAR + TIME
# ---------------------------------
@booking_bp.route("/api/bookings/<booking_id>/assign", methods=["PUT"])
def assign_booking(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    data = request.json

    # Departure Time
    booking.departure_time = datetime.strptime(
        data["departure_time"],
        "%H:%M"
    ).time()

    # Driver Details
    booking.driver_name = data["driver_name"]
    booking.driver_phone = data["driver_phone"]

    # Car Details
    booking.car_name = data["car_name"]
    booking.car_number = data["car_number"]

    db.session.commit()

    return jsonify({
        "message": "Booking Details Updated Successfully"
    })
# ---------------------------------
# GET SINGLE BOOKING
# ---------------------------------
@booking_bp.route("/api/bookings/<booking_id>", methods=["GET"])
def get_single_booking(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    return jsonify({

        "booking_id": booking.booking_id,
        "customer_name": booking.customer_name,
        "phone": booking.phone,
        "pickup_location": booking.pickup_location,
        "drop_location": booking.drop_location,
        "journey_date": str(booking.journey_date),

        "passengers": booking.passengers,
        "seat_no": booking.seat_no,

        "driver_name": booking.driver_name,
        "driver_phone": booking.driver_phone,

        "car_name": booking.car_name,
        "car_number": booking.car_number,

        "departure_time": str(booking.departure_time)
        if booking.departure_time else "",

        "status": booking.status,
        "payment_status": booking.payment_status

    })
# 
# ----------------------------------------
# UPDATE DRIVER LIVE LOCATION
# ----------------------------------------

@booking_bp.route("/api/bookings/<booking_id>/location", methods=["PUT"])
def update_driver_location(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    data = request.json

    booking.driver_lat = data.get("driver_lat")
    booking.driver_lng = data.get("driver_lng")
    booking.tracking_status = "ON"

    db.session.commit()

    return jsonify({
        "message": "Location Updated Successfully"
    })
# ----------------------------------------
# GET DRIVER LIVE LOCATION
# ----------------------------------------

@booking_bp.route("/api/bookings/<booking_id>/location", methods=["GET"])
def get_driver_location(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    return jsonify({

        "driver_lat": booking.driver_lat,
        "driver_lng": booking.driver_lng,
        "tracking_status": booking.tracking_status

    })
# ---------------------------------
# DELETE BOOKING
# ---------------------------------

@booking_bp.route("/api/bookings/<booking_id>", methods=["DELETE"])
def delete_booking(booking_id):

    booking = Booking.query.filter_by(
        booking_id=booking_id
    ).first()

    if not booking:
        return jsonify({
            "message": "Booking Not Found"
        }), 404

    db.session.delete(booking)
    db.session.commit()

    return jsonify({
        "message": "Booking Deleted Successfully"
    }), 200