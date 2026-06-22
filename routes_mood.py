from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, MoodEntry
from datetime import date

mood_bp = Blueprint("mood", __name__, url_prefix="/api/mood")


@mood_bp.route("", methods=["GET"])
@jwt_required()
def list_entries():
    user_id = int(get_jwt_identity())
    entries = MoodEntry.query.filter_by(user_id=user_id).order_by(MoodEntry.date.desc(), MoodEntry.id.desc()).limit(30).all()
    return jsonify([{
        "id": e.id, "emoji": e.emoji, "sleep_hours": e.sleep_hours,
        "stress_level": e.stress_level, "text": e.text,
        "date": e.date, "created_at": e.created_at.isoformat()
    } for e in entries])


@mood_bp.route("", methods=["POST"])
@jwt_required()
def add_entry():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    entry = MoodEntry(
        user_id=user_id,
        emoji=data["emoji"],
        sleep_hours=float(data.get("sleep_hours", 7)),
        stress_level=int(data.get("stress_level", 2)),
        text=data.get("text", ""),
        date=data.get("date", date.today().isoformat()),
    )
    db.session.add(entry)
    db.session.commit()
    return jsonify({"message": "已保存", "id": entry.id}), 201
