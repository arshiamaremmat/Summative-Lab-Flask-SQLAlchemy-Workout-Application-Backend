from datetime import date
from marshmallow import Schema, fields, validates, validates_schema, ValidationError

# ---------------------------
# Nested / helper schemas
# ---------------------------

class ExerciseLiteSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str()
    category = fields.Str()
    equipment_needed = fields.Bool()


class WorkoutLiteSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date()
    duration_minutes = fields.Int()
    notes = fields.Str(allow_none=True)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True, load_only=True)
    exercise_id = fields.Int(required=True, load_only=True)

    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)

    # When dumping, include the related exercise
    exercise = fields.Nested(ExerciseLiteSchema, dump_only=True)

    @validates("reps")
    def validate_reps(self, value):
        if value is not None and value < 0:
            raise ValidationError("reps must be non-negative.")

    @validates("sets")
    def validate_sets(self, value):
        if value is not None and value < 0:
            raise ValidationError("sets must be non-negative.")

    @validates("duration_seconds")
    def validate_duration(self, value):
        if value is not None and value < 0:
            raise ValidationError("duration_seconds must be non-negative.")

    @validates_schema
    def validate_metric_combo(self, data, **kwargs):
        reps = data.get("reps")
        sets = data.get("sets")
        dur = data.get("duration_seconds")
        if not ((reps is not None and sets is not None) or (dur is not None)):
            raise ValidationError("Provide (reps AND sets) OR duration_seconds.")


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool(required=True)

    @validates("name")
    def validate_name(self, value):
        if not value or len(value.strip()) < 2:
            raise ValidationError("name must be at least 2 characters.")

    @validates("category")
    def validate_category(self, value):
        allowed = {"strength", "cardio", "mobility", "balance", "core"}
        if value is None or value.lower() not in allowed:
            raise ValidationError(f"category must be one of: {', '.join(sorted(allowed))}.")


class ExerciseDetailSchema(ExerciseSchema):
    # Include associated workouts (lite) plus pivot details if desired
    workouts = fields.List(fields.Nested(WorkoutLiteSchema), dump_only=True)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str(allow_none=True)

    @validates("date")
    def validate_date(self, value):
        if value > date.today():
            raise ValidationError("date cannot be in the future.")

    @validates("duration_minutes")
    def validate_duration(self, value):
        if value is None or value <= 0:
            raise ValidationError("duration_minutes must be a positive integer.")


class WorkoutDetailSchema(WorkoutSchema):
    # Include associated exercises via association object with pivot metrics
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)
