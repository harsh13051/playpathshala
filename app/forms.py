from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, EqualTo


# ----------------- AUTH FORMS -----------------
class RegisterForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired(), Length(min=3, max=64)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField(
        "Confirm Password", validators=[DataRequired(), EqualTo("password")]
    )
    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")


# ----------------- COURSE/LESSON FORMS -----------------
class CourseForm(FlaskForm):
    title = StringField("Course Title", validators=[DataRequired(), Length(min=3, max=200)])
    description = TextAreaField("Description")
    submit = SubmitField("Save Course")


class LessonForm(FlaskForm):
    title = StringField("Lesson Title", validators=[DataRequired(), Length(min=3, max=200)])
    content = TextAreaField("Content")
    submit = SubmitField("Save Lesson")
