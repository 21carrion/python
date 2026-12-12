import pytest
from sqlalchemy import text
from db_utils import SessionLocal


@pytest.fixture
def db_session():
    session = SessionLocal()
    yield session
    session.close()


# ==========================================
# Тесты для таблицы student
# ==========================================

@pytest.fixture
def temp_student(db_session):
    db_session.execute(
        text("INSERT INTO student (name) VALUES (:name)"),
        {"name": "Тестовый Студент"}
    )
    db_session.commit()

    student_id = db_session.execute(
        text("SELECT id FROM student WHERE name = :name"),
        {"name": "Тестовый Студент"}
    ).scalar()

    yield student_id

    db_session.execute(
        text("DELETE FROM student WHERE id = :id"),
        {"id": student_id}
    )
    db_session.commit()


def test_student_update(db_session, temp_student):
    student_id = temp_student

    db_session.execute(
        text("UPDATE student SET name = :new_name WHERE id = :id"),
        {"new_name": "Обновленный Студент", "id": student_id}
    )
    db_session.commit()

    new_name = db_session.execute(
        text("SELECT name FROM student WHERE id = :id"),
        {"id": student_id}
    ).scalar()

    assert new_name == "Обновленный Студент"


# ==========================================
# Тесты для таблицы subject
# ==========================================

@pytest.fixture
def temp_subject(db_session):
    db_session.execute(
        text("INSERT INTO subject (name) VALUES (:name)"),
        {"name": "Тестовый Предмет"}
    )
    db_session.commit()

    subject_id = db_session.execute(
        text("SELECT id FROM subject WHERE name = :name"),
        {"name": "Тестовый Предмет"}
    ).scalar()

    yield subject_id

    db_session.execute(
        text("DELETE FROM subject WHERE id = :id"),
        {"id": subject_id}
    )
    db_session.commit()


def test_subject_update(db_session, temp_subject):
    subject_id = temp_subject

    db_session.execute(
        text("UPDATE subject SET name = :new_name WHERE id = :id"),
        {"new_name": "Обновленный Предмет", "id": subject_id}
    )
    db_session.commit()

    new_name = db_session.execute(
        text("SELECT name FROM subject WHERE id = :id"),
        {"id": subject_id}
    ).scalar()

    assert new_name == "Обновленный Предмет"


# ==========================================
# Тесты для таблицы teacher
# ==========================================

@pytest.fixture
def temp_teacher(db_session):
    db_session.execute(
        text("INSERT INTO teacher (name) VALUES (:name)"),
        {"name": "Тестовый Учитель"}
    )
    db_session.commit()

    teacher_id = db_session.execute(
        text("SELECT id FROM teacher WHERE name = :name"),
        {"name": "Тестовый Учитель"}
    ).scalar()

    yield teacher_id

    db_session.execute(
        text("DELETE FROM teacher WHERE id = :id"),
        {"id": teacher_id}
    )
    db_session.commit()


def test_teacher_update(db_session, temp_teacher):
    teacher_id = temp_teacher

    db_session.execute(
        text("UPDATE teacher SET name = :new_name WHERE id = :id"),
        {"new_name": "Обновленный Учитель", "id": teacher_id}
    )
    db_session.commit()

    new_name = db_session.execute(
        text("SELECT name FROM teacher WHERE id = :id"),
        {"id": teacher_id}
    ).scalar()

    assert new_name == "Обновленный Учитель"
