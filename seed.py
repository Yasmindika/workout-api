#!/usr/bin/env python3

from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():

    print("Clearing database...")

    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Seeding database...")

    # Exercises
    pushups = Exercise(
        name="Push Ups",
        category="Strength",
        equipment_needed=False
    )

    squats = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed=False
    )

    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )

    db.session.add_all([pushups, squats, running])
    db.session.commit()

    # Workouts
    workout1 = Workout(
        date=date(2026, 7, 28),
        duration_minutes=45,
        notes="Morning workout"
    )

    workout2 = Workout(
        date=date(2026, 7, 29),
        duration_minutes=30,
        notes="Leg day"
    )

    db.session.add_all([workout1, workout2])
    db.session.commit()

    # Workout Exercises
    we1 = WorkoutExercise(
        workout=workout1,
        exercise=pushups,
        reps=15,
        sets=3
    )

    we2 = WorkoutExercise(
        workout=workout1,
        exercise=running,
        duration_seconds=600
    )

    we3 = WorkoutExercise(
        workout=workout2,
        exercise=squats,
        reps=12,
        sets=4
    )

    db.session.add_all([we1, we2, we3])
    db.session.commit()

    print("Database seeded successfully!")