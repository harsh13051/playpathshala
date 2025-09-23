import json
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin
from app import db, login

# ----------------- USER MODEL -----------------
class User(UserMixin, db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(512), nullable=False)  # long enough for hashes

    xp = db.Column(db.Integer, default=0)      # gamification: XP points
    points = db.Column(db.Integer, default=0)  # gamification: reward points

    # -------- Password Handling --------
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    # -------- Gamification Helpers --------
    @property
    def level(self):
        # every 100 XP = 1 level
        return self.xp // 100

    def award_xp(self, amount):
        self.xp += amount

    def award_points(self, amount):
        self.points += amount


# ----------------- COURSE MODEL -----------------
class Course(db.Model):
    __tablename__ = "course"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)

    # ✅ New fields for Class + Subject
    grade = db.Column(db.Integer, nullable=False)  # Class 1–10
    subject = db.Column(db.String(100), nullable=False)  # Math, English, Hindi, Sanskrit

    lessons = db.relationship(
        "Lesson", backref="course", lazy=True, cascade="all, delete-orphan"
    )


# ----------------- LESSON MODEL -----------------
class Lesson(db.Model):
    __tablename__ = "lesson"

    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    order = db.Column(db.Integer, default=1)

    quiz = db.relationship("Quiz", uselist=False, backref="lesson")


# ----------------- QUIZ MODEL -----------------
class Quiz(db.Model):
    __tablename__ = "quiz"

    id = db.Column(db.Integer, primary_key=True)
    lesson_id = db.Column(db.Integer, db.ForeignKey("lesson.id"), nullable=False)
    title = db.Column(db.String(200), nullable=False)

    questions = db.relationship(
        "Question", backref="quiz", lazy=True, cascade="all, delete-orphan"
    )


# ----------------- QUESTION MODEL -----------------
class Question(db.Model):
    __tablename__ = "question"

    id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey("quiz.id"), nullable=False)
    text = db.Column(db.String(255), nullable=False)
    choices_json = db.Column(db.Text, nullable=False)  # store choices as JSON string
    correct_index = db.Column(db.Integer, nullable=False)
    points = db.Column(db.Integer, default=10)

    @property
    def choices(self):
        try:
            return json.loads(self.choices_json)
        except Exception:
            return []


# ----------------- USER PROGRESS MODEL -----------------
class UserProgress(db.Model):
    __tablename__ = "user_progress"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    lesson_id = db.Column(db.Integer, db.ForeignKey("lesson.id"))
    completed = db.Column(db.Boolean, default=False)
    quiz_score = db.Column(db.Integer, default=0)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)


# ----------------- BADGE MODEL -----------------
class Badge(db.Model):
    __tablename__ = "badge"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    criteria = db.Column(db.String(120))  # e.g., "Complete 5 lessons"


# ----------------- ENROLLMENT MODEL -----------------
class Enrollment(db.Model):
    __tablename__ = "enrollment"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey("course.id"), nullable=False)
    enrolled_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    user = db.relationship("User", backref="enrollments", lazy=True)
    course = db.relationship("Course", backref="enrollments", lazy=True)


# ----------------- FLASK-LOGIN -----------------
@login.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

