# server/app.py
from flask import Flask, jsonify
from flask_migrate import Migrate
from models import db, Exercise, Workout, WorkoutExercise  # import models so Alembic "sees" them

def create_app(test_config=None):
    app = Flask(__name__)
    app.config.setdefault("SQLALCHEMY_DATABASE_URI", "sqlite:///app.db")
    app.config.setdefault("SQLALCHEMY_TRACK_MODIFICATIONS", False)

    if test_config:
        app.config.update(test_config)

    db.init_app(app)
    Migrate(app, db)

    @app.route("/")
    def index():
        return jsonify({"ok": True})

    @app.route("/workouts")
    def workouts():
        return jsonify([])

    @app.route("/exercises")
    def exercises():
        return jsonify([])

    return app

if __name__ == "__main__":
    create_app().run(port=5555, debug=True)

