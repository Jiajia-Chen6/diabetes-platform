from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, GlucoseRecord
from datetime import date

glucose_bp = Blueprint("glucose", __name__, url_prefix="/api/glucose")


@glucose_bp.route("", methods=["GET"])
@jwt_required()
def list_records():
    user_id = int(get_jwt_identity())
    records = GlucoseRecord.query.filter_by(user_id=user_id).order_by(GlucoseRecord.date.desc(), GlucoseRecord.id.desc()).limit(50).all()
    return jsonify([{
        "id": r.id, "value": r.value, "period": r.period,
        "date": r.date, "note": r.note, "created_at": r.created_at.isoformat()
    } for r in records])


@glucose_bp.route("/trend", methods=["GET"])
@jwt_required()
def trend():
    user_id = int(get_jwt_identity())
    records = GlucoseRecord.query.filter_by(user_id=user_id).order_by(GlucoseRecord.date.asc()).all()
    data = {}
    for r in records:
        if r.date not in data:
            data[r.date] = {}
        data[r.date][r.period] = r.value
    return jsonify(data)


@glucose_bp.route("", methods=["POST"])
@jwt_required()
def add_record():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    record = GlucoseRecord(
        user_id=user_id,
        value=float(data["value"]),
        period=data["period"],
        date=data.get("date", date.today().isoformat()),
        note=data.get("note", ""),
    )
    db.session.add(record)
    db.session.commit()
    return jsonify({"message": "记录已保存", "id": record.id}), 201
