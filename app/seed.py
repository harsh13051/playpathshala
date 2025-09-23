from app import create_app, db
from app.models import User, Course, Enrollment  # make sure Enrollment exists

app = create_app()

with app.app_context():
    # Reset database
    db.drop_all()
    db.create_all()

    # Users (admins, teachers, students)
    users = [
        User(username="admin", email="admin@playpathshala.com", role="admin"),
        User(username="teacher_math", email="math_teacher@playpathshala.com", role="teacher"),
        User(username="teacher_english", email="english_teacher@playpathshala.com", role="teacher"),
        User(username="teacher_hindi", email="hindi_teacher@playpathshala.com", role="teacher"),
        User(username="teacher_sanskrit", email="sanskrit_teacher@playpathshala.com", role="teacher"),
        User(username="teacher_science", email="science_teacher@playpathshala.com", role="teacher"),
        User(username="teacher_history", email="history_teacher@playpathshala.com", role="teacher"),
        User(username="student1", email="student1@playpathshala.com", role="student"),
        User(username="student2", email="student2@playpathshala.com", role="student"),
        User(username="student3", email="student3@playpathshala.com", role="student"),
        User(username="student4", email="student4@playpathshala.com", role="student"),
        User(username="student5", email="student5@playpathshala.com", role="student"),
    ]

    # Courses
    courses = [
        Course(title="Mathematics", description="Learn basic arithmetic and algebra."),
        Course(title="English", description="Improve grammar, vocabulary, and comprehension."),
        Course(title="Hindi", description="Learn Hindi language and literature."),
        Course(title="Sanskrit", description="Introduction to classical Sanskrit."),
        Course(title="Science", description="Basic concepts in physics, chemistry, and biology."),
        Course(title="History", description="World and Indian history overview."),
    ]

    # Save users and courses
    db.session.add_all(users + courses)
    db.session.commit()

    # Enrollments (students into courses)
    enrollments = [
        Enrollment(user_id=8, course_id=1),  # student1 → Math
        Enrollment(user_id=8, course_id=2),  # student1 → English
        Enrollment(user_id=9, course_id=3),  # student2 → Hindi
        Enrollment(user_id=9, course_id=4),  # student2 → Sanskrit
        Enrollment(user_id=10, course_id=5), # student3 → Science
        Enrollment(user_id=11, course_id=1), # student4 → Math
        Enrollment(user_id=11, course_id=6), # student4 → History
        Enrollment(user_id=12, course_id=2), # student5 → English
        Enrollment(user_id=12, course_id=5), # student5 → Science
    ]

    db.session.add_all(enrollments)
    db.session.commit()

    print("✅ Database seeded with users, courses, and enrollments!")
