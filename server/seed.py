# server/seed.py
#!/usr/bin/env python3
from faker import Faker
from app import app        # uses the top-level app.py
from server.models import db, Exercise, Workout, WorkoutExercise
from datetime import date
import random

fake = Faker()

with app.app_context():
    db.drop_all()
    db.create_all()

    # Seed some exercises
    exercises = []
    for _ in range(5):
        e = Exercise(
            name=fake.word(),
            category=fake.word(),
            equipment_needed=random.choice([True, False])
        )
        db.session.add(e)
        exercises.append(e)

    # Seed workouts
    workouts = []
    for _ in range(3):
        w = Workout(
            date=date.today(),
            duration_minutes=random.randint(20, 90),
            notes=fake.sentence()
        )
        db.session.add(w)
        workouts.append(w)

    db.session.commit()

    # Join table
    for w in workouts:
        for e in random.sample(exercises, 2):
            we = WorkoutExercise(
                workout=w,
                exercise=e,
                reps=random.randint(5, 15),
                sets=random.randint(1, 4),
                duration_seconds=random.randint(30, 180)
            )
            db.session.add(we)

    db.session.commit()
    print("Seed complete.")
