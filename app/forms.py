from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, SelectField, IntegerField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange

# ----------------- AUTH FORMS -----------------
class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=20)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


# ----------------- COURSE/LESSON FORMS -----------------
class CourseForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    description = TextAreaField("Description", validators=[DataRequired()])
    
    # ✅ NEW FIELDS
    grade = SelectField(
        "Grade",
        choices=[(i, f"Class {i}") for i in range(1, 11)],
        coerce=int,
        validators=[DataRequired()]
    )
    subject = SelectField(
        "Subject",
        choices=[("Math", "Math"), ("English", "English"), ("Hindi", "Hindi"), ("Sanskrit", "Sanskrit")],
        validators=[DataRequired()]
    )

    submit = SubmitField("Create Course")


class LessonForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    content = TextAreaField("Content", validators=[DataRequired()])
    submit = SubmitField("Create Lesson")

