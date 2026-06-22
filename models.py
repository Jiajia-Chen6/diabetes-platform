from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    name = db.Column(db.String(80), default="")
    phone = db.Column(db.String(20), default="")
    gender = db.Column(db.String(10), default="男")
    birth_date = db.Column(db.String(20), default="")
    diabetes_type = db.Column(db.String(50), default="2型糖尿病")
    diagnosed_date = db.Column(db.String(20), default="")
    goal = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    glucose_records = db.relationship("GlucoseRecord", backref="user", lazy=True)
    mood_entries = db.relationship("MoodEntry", backref="user", lazy=True)
    medications = db.relationship("Medication", backref="user", lazy=True)
    assessments = db.relationship("Assessment", backref="user", lazy=True)
    posts = db.relationship("Post", backref="user", lazy=True)


class GlucoseRecord(db.Model):
    __tablename__ = "glucose_records"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    value = db.Column(db.Float, nullable=False)
    period = db.Column(db.String(20), nullable=False)
    date = db.Column(db.String(20), nullable=False, default=lambda: date.today().isoformat())
    note = db.Column(db.String(200), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class MoodEntry(db.Model):
    __tablename__ = "mood_entries"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    emoji = db.Column(db.String(10), nullable=False)
    sleep_hours = db.Column(db.Float, default=7)
    stress_level = db.Column(db.Integer, default=2)
    text = db.Column(db.Text, default="")
    date = db.Column(db.String(20), nullable=False, default=lambda: date.today().isoformat())
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Medication(db.Model):
    __tablename__ = "medications"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    dosage = db.Column(db.String(50), nullable=False)
    frequency = db.Column(db.String(20), nullable=False)
    times = db.Column(db.String(100), nullable=False)
    note = db.Column(db.String(200), default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    records = db.relationship("MedicationRecord", backref="medication", lazy=True)


class MedicationRecord(db.Model):
    __tablename__ = "medication_records"
    id = db.Column(db.Integer, primary_key=True)
    medication_id = db.Column(db.Integer, db.ForeignKey("medications.id"), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    taken = db.Column(db.Boolean, default=False)
    date = db.Column(db.String(20), nullable=False, default=lambda: date.today().isoformat())
    time_slot = db.Column(db.String(10), default="")


class Assessment(db.Model):
    __tablename__ = "assessments"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    scale_type = db.Column(db.String(20), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    level = db.Column(db.String(20), nullable=False)
    answers = db.Column(db.Text, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Post(db.Model):
    __tablename__ = "posts"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    nickname = db.Column(db.String(50), nullable=False)
    avatar_color = db.Column(db.String(20), default="#2d8a6e")
    tag = db.Column(db.String(20), nullable=False)
    content = db.Column(db.Text, nullable=False)
    likes = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Notification(db.Model):
    __tablename__ = "notifications"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
