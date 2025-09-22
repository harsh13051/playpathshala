from flask import Blueprint, render_template, redirect, url_for, flash, request, current_app, jsonify
from flask_login import login_user, login_required, logout_user, current_user
from . import db, login
from .models import User, Course, Lesson, Quiz, Question, UserProgress, Badge
from .forms import RegisterForm, LoginForm, CourseForm, LessonForm
import json

# ----------------- BLUEPRINTS -----------------
main_bp = Blueprint("main", __name__)
auth_bp = Blueprint("auth", __name__)
admin_bp = Blueprint("admin", __name__)
api_bp = Blueprint("api", __name__)

# ----------------- SAMPLE ROUTE -----------------
@main_bp.route("/")
def home():
    return "Welcome to PlayPathshala 🚀"
