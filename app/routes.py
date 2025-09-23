from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, login_required, logout_user, current_user
from . import db
from .models import User, Course, Lesson, Quiz, Question, UserProgress, Badge
from .forms import RegisterForm, LoginForm, CourseForm, LessonForm

# ----------------- BLUEPRINTS -----------------
main_bp = Blueprint("main", __name__)
auth_bp = Blueprint("auth", __name__)
admin_bp = Blueprint("admin", __name__)
api_bp = Blueprint("api", __name__)

# ----------------- MAIN ROUTES -----------------
@main_bp.route("/")
def home():
    grade = request.args.get("grade", type=int)
    subject = request.args.get("subject")

    q = Course.query
    if grade:
        q = q.filter_by(grade=grade)
    if subject:
        q = q.filter_by(subject=subject)

    courses = q.all()
    return render_template("home.html", courses=courses)


@main_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html", user=current_user)


@main_bp.route("/course/<int:id>")
def course_detail(id):
    course = Course.query.get_or_404(id)
    return render_template("course.html", course=course)


@main_bp.route("/lesson/<int:lesson_id>", methods=["GET", "POST"])
@login_required
def view_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)

    if request.method == "POST":
        progress = UserProgress.query.filter_by(
            user_id=current_user.id, lesson_id=lesson.id
        ).first()
        if not progress:
            progress = UserProgress(user_id=current_user.id, lesson_id=lesson.id, completed=True)
            db.session.add(progress)
        else:
            progress.completed = True
        db.session.commit()
        flash("✅ Lesson marked as completed!", "success")
        return redirect(url_for("main.dashboard"))

    return render_template("lesson.html", lesson=lesson)

# ----------------- AUTH ROUTES -----------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash("✅ Account created successfully! Please log in.", "success")
        return redirect(url_for("auth.login"))
    return render_template("register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash("👋 Logged in successfully!", "success")
            return redirect(url_for("main.dashboard"))
        else:
            flash("❌ Invalid email or password", "danger")
    return render_template("login.html", form=form)


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("👋 You have been logged out.", "info")
    return redirect(url_for("main.home"))

# ----------------- ADMIN ROUTES -----------------
@admin_bp.route("/courses/new", methods=["GET", "POST"])
@login_required
def create_course():
    form = CourseForm()
    if form.validate_on_submit():
        course = Course(
            title=form.title.data,
            description=form.description.data,
            grade=form.grade.data,
            subject=form.subject.data,
        )
        db.session.add(course)
        db.session.commit()
        flash(
            f"✅ Course '{course.title}' (Class {course.grade} - {course.subject}) created!",
            "success",
        )
        return redirect(url_for("main.home"))
    return render_template("admin/new_course.html", form=form)

# ----------------- API ROUTES -----------------
@api_bp.route("/api/courses")
def api_courses():
    grade = request.args.get("grade", type=int)
    subject = request.args.get("subject")

    q = Course.query
    if grade:
        q = q.filter_by(grade=grade)
    if subject:
        q = q.filter_by(subject=subject)

    courses = q.all()
    return jsonify([
        {
            "id": c.id,
            "title": c.title,
            "description": c.description,
            "grade": c.grade,
            "subject": c.subject,
        }
        for c in courses
    ])


@api_bp.route("/api/course/<int:course_id>")
def api_course_detail(course_id):
    course = Course.query.get_or_404(course_id)
    return jsonify({
        "id": course.id,
        "title": course.title,
        "description": course.description,
        "grade": course.grade,
        "subject": course.subject,
        "lessons": [
            {"id": l.id, "title": l.title, "order": l.order}
            for l in course.lessons
        ],
    })


@api_bp.route("/api/lesson/<int:lesson_id>")
def api_lesson(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)
    return jsonify({
        "id": lesson.id,
        "title": lesson.title,
        "content": lesson.content,
        "order": lesson.order,
        "quiz_id": lesson.quiz.id if lesson.quiz else None,
    })


@api_bp.route("/api/quiz/<int:quiz_id>")
def api_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    return jsonify({
        "id": quiz.id,
        "title": quiz.title,
        "questions": [
            {
                "id": q.id,
                "text": q.text,
                "choices": q.choices,
                "points": q.points,
            }
            for q in quiz.questions
        ],
    })

# ----------------- API: STUDENT PROGRESS -----------------
@api_bp.route("/api/lesson/<int:lesson_id>/complete", methods=["POST"])
@login_required
def api_mark_lesson_complete(lesson_id):
    lesson = Lesson.query.get_or_404(lesson_id)

    progress = UserProgress.query.filter_by(
        user_id=current_user.id, lesson_id=lesson.id
    ).first()
    if not progress:
        progress = UserProgress(user_id=current_user.id, lesson_id=lesson.id, completed=True)
        db.session.add(progress)
    else:
        progress.completed = True
    db.session.commit()

    return jsonify({"status": "success", "message": "Lesson marked complete"})


@api_bp.route("/api/quiz/<int:quiz_id>/submit", methods=["POST"])
@login_required
def api_submit_quiz(quiz_id):
    quiz = Quiz.query.get_or_404(quiz_id)
    data = request.json or {}
    answers = data.get("answers", {})

    score = 0
    results = []
    for q in quiz.questions:
        user_answer = answers.get(str(q.id))
        correct = (user_answer == q.correct_answer)
        if correct:
            score += q.points
        results.append({
            "question_id": q.id,
            "user_answer": user_answer,
            "correct_answer": q.correct_answer,
            "correct": correct,
            "points": q.points,
        })

    return jsonify({
        "quiz_id": quiz.id,
        "score": score,
        "results": results,
    })

