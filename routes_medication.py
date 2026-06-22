from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Medication, MedicationRecord
from datetime import date

med_bp = Blueprint("medication", __name__, url_prefix="/api/medication")


@med_bp.route("", methods=["GET"])
@jwt_required()
def list_medications():
    user_id = int(get_jwt_identity())
    meds = Medication.query.filter_by(user_id=user_id).all()
    result = []
    for m in meds:
        today_records = MedicationRecord.query.filter_by(
            medication_id=m.id, date=date.today().isoformat()
        ).all()
        taken_count = sum(1 for r in today_records if r.taken)
        times_list = m.times.split(" · ")
        total = len(times_list)

        status = "待服"
        if taken_count == total:
            status = "已服"
        elif any(not r.taken for r in today_records):
            status = "部分"

        result.append({
            "id": m.id, "name": m.name, "dosage": m.dosage,
            "frequency": m.frequency, "times": m.times, "note": m.note,
            "taken_count": taken_count, "total_count": total, "status": status,
        })
    return jsonify(result)


@med_bp.route("", methods=["POST"])
@jwt_required()
def add_medication():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    med = Medication(
        user_id=user_id,
        name=data["name"],
        dosage=data["dosage"],
        frequency=data["frequency"],
        times=data["times"],
        note=data.get("note", ""),
    )
    db.session.add(med)
    db.session.commit()
    return jsonify({"message": "已添加", "id": med.id}), 201


@med_bp.route("/<int:med_id>/take", methods=["POST"])
@jwt_required()
def mark_taken(med_id):
    user_id = int(get_jwt_identity())
    data = request.get_json()
    time_slot = data.get("time_slot", "")
    today = date.today().isoformat()

    existing = MedicationRecord.query.filter_by(
        medication_id=med_id, user_id=user_id, date=today, time_slot=time_slot
    ).first()
    if existing:
        existing.taken = True
    else:
        record = MedicationRecord(
            medication_id=med_id, user_id=user_id,
            taken=True, date=today, time_slot=time_slot
        )
        db.session.add(record)
    db.session.commit()
    return jsonify({"message": "已标记"})


@med_bp.route("/summary", methods=["GET"])
@jwt_required()
def summary():
    user_id = int(get_jwt_identity())
    today = date.today().isoformat()
    records = MedicationRecord.query.filter_by(user_id=user_id, date=today).all()
    total = len(records)
    taken = sum(1 for r in records if r.taken)
    return jsonify({"total": total, "taken": taken, "rate": round(taken / total * 100) if total else 0})
