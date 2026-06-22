from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, GlucoseRecord, MoodEntry, Assessment, Medication, MedicationRecord

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/api/dashboard")


@dashboard_bp.route("/overview", methods=["GET"])
@jwt_required()
def overview():
    user_id = int(get_jwt_identity())

    # 统计
    glucose_count = GlucoseRecord.query.filter_by(user_id=user_id).count()
    mood_count = MoodEntry.query.filter_by(user_id=user_id).count()
    assessment_count = Assessment.query.filter_by(user_id=user_id).count()

    # 用药依从率
    med_records = MedicationRecord.query.filter_by(user_id=user_id).all()
    total = len(med_records)
    taken = sum(1 for r in med_records if r.taken)
    adherence = round(taken / total * 100) if total else 0

    # 最近一次血糖
    last_glucose = GlucoseRecord.query.filter_by(user_id=user_id).order_by(GlucoseRecord.id.desc()).first()
    # 最近一次情绪
    last_mood = MoodEntry.query.filter_by(user_id=user_id).order_by(MoodEntry.id.desc()).first()

    return jsonify({
        "glucose_count": glucose_count,
        "mood_count": mood_count,
        "assessment_count": assessment_count,
        "adherence": adherence,
        "last_glucose": {
            "value": last_glucose.value, "period": last_glucose.period, "date": last_glucose.date
        } if last_glucose else None,
        "last_mood": {
            "emoji": last_mood.emoji, "date": last_mood.date
        } if last_mood else None,
    })
