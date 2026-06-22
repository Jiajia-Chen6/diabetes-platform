from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Assessment

assess_bp = Blueprint("assessment", __name__, url_prefix="/api/assessment")


@assess_bp.route("", methods=["POST"])
@jwt_required()
def submit():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    assessment = Assessment(
        user_id=user_id,
        scale_type=data["scale_type"],
        score=int(data["score"]),
        level=data["level"],
        answers=data.get("answers", ""),
    )
    db.session.add(assessment)
    db.session.commit()
    return jsonify({"message": "已保存", "id": assessment.id}), 201


@assess_bp.route("", methods=["GET"])
@jwt_required()
def history():
    user_id = int(get_jwt_identity())
    assessments = Assessment.query.filter_by(user_id=user_id).order_by(Assessment.created_at.desc()).limit(20).all()
    return jsonify([{
        "id": a.id, "scale_type": a.scale_type, "score": a.score,
        "level": a.level, "created_at": a.created_at.isoformat()
    } for a in assessments])


@assess_bp.route("/stats", methods=["GET"])
@jwt_required()
def stats():
    user_id = int(get_jwt_identity())
    count = Assessment.query.filter_by(user_id=user_id).count()
    return jsonify({"total": count})
