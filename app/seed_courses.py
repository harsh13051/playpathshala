from app import create_app, db
from app.models import Course

def seed_courses():
    subjects = ["Math", "English", "Hindi", "Sanskrit"]
    courses = []

    for grade in range(1, 11):  # Classes 1 to 10
        for subject in subjects:
            title = f"Class {grade} {subject}"
            description = f"This is the {subject} course for Class {grade}."
            courses.append(
                Course(
                    title=title,
                    description=description,
                    grade=grade,
                    subject=subject
                )
            )

    db.session.bulk_save_objects(courses)
    db.session.commit()
    print("✅ Seeded courses for Class 1–10 (Math, English, Hindi, Sanskrit)")

if __name__ == "__main__":
    app = create_app()
    with app.app_context():
        seed_courses()
