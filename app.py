import os
from flask import Flask, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import Config
from models import db

jwt = JWTManager()


def create_app():
    app = Flask(__name__, static_folder="static", static_url_path="")
    app.config.from_object(Config)

    CORS(app)
    db.init_app(app)
    jwt.init_app(app)

    with app.app_context():
        db.create_all()

    # 注册蓝图
    from routes_auth import auth_bp
    from routes_glucose import glucose_bp
    from routes_mood import mood_bp
    from routes_medication import med_bp
    from routes_assessment import assess_bp
    from routes_community import community_bp
    from routes_dashboard import dashboard_bp
    from routes_notification import notification_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(glucose_bp)
    app.register_blueprint(mood_bp)
    app.register_blueprint(med_bp)
    app.register_blueprint(assess_bp)
    app.register_blueprint(community_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(notification_bp)

    # 静态页面
    @app.route("/")
    def index():
        return send_from_directory(app.static_folder, "首页.html")

    @app.route("/<path:filename>")
    def static_files(filename):
        return send_from_directory(app.static_folder, filename)

    return app


if __name__ == "__main__":
    app = create_app()
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "1") == "1"
    app.run(host="0.0.0.0", port=port, debug=debug)
