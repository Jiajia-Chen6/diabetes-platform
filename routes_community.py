from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, Post
import random

community_bp = Blueprint("community", __name__, url_prefix="/api/community")

NICKNAMES = ["匿名阳光", "匿名糖友", "匿名希望", "匿名勇气", "匿名平安", "匿名微笑", "匿名坚持", "匿名温暖"]
COLORS = ["#2d8a6e", "#e67e22", "#3498db", "#9b59b6", "#e74c3c", "#1abc9c", "#f39c12", "#2980b9"]


def random_id():
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(random.choice(chars) for _ in range(4))


@community_bp.route("/posts", methods=["GET"])
def list_posts():
    posts = Post.query.order_by(Post.created_at.desc()).limit(30).all()
    return jsonify([{
        "id": p.id, "nickname": p.nickname, "avatar_color": p.avatar_color,
        "tag": p.tag, "content": p.content, "likes": p.likes,
        "created_at": p.created_at.isoformat()
    } for p in posts])


@community_bp.route("/posts", methods=["POST"])
@jwt_required()
def create_post():
    user_id = int(get_jwt_identity())
    data = request.get_json()
    idx = random.randint(0, len(NICKNAMES) - 1)
    post = Post(
        user_id=user_id,
        nickname=f"{NICKNAMES[idx]} #{random_id()}",
        avatar_color=COLORS[idx % len(COLORS)],
        tag=data["tag"],
        content=data["content"],
    )
    db.session.add(post)
    db.session.commit()
    return jsonify({"message": "发布成功", "id": post.id}), 201


@community_bp.route("/posts/<int:post_id>/like", methods=["POST"])
def like_post(post_id):
    post = Post.query.get(post_id)
    if not post:
        return jsonify({"error": "帖子不存在"}), 404
    post.likes += 1
    db.session.commit()
    return jsonify({"likes": post.likes})
