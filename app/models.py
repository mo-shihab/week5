from sqlalchemy import Table, Column, Integer, String, Text, DateTime, ForeignKey, MetaData
from datetime import datetime
metadata = MetaData()


users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("username", String(150), unique=True, nullable=False),
    Column("email", String(150), unique=True, nullable=False),
    Column("password", String(255), nullable=False),
    Column("phone", String(50)),
    Column("age", Integer),
    Column("major", String(255)),
    Column("created_at", DateTime, default=datetime.utcnow),
    Column("updated_at", DateTime, default=datetime.utcnow),
)

skills = Table(
    "skills",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String(150), unique=True, nullable=False),
    Column("description", Text),
    Column("created_at", DateTime, default=datetime.utcnow),
    Column("updated_at", DateTime, default=datetime.utcnow),
)


user_skills = Table(
    "user_skills",
    metadata,
    Column("id", Integer, primary_key=True),

    Column("user_id", Integer, ForeignKey("users.id")),
    Column("skill_id", Integer, ForeignKey("skills.id")),

    Column("proficiency_level", String(20)),

    Column("created_at", DateTime, default=datetime.utcnow),
    Column("updated_at", DateTime, default=datetime.utcnow),
)


courses = Table(
    "courses",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String(255), nullable=False),
    Column("description", Text),
    Column("instructor", String(255)),
    Column("skill_requirements", Text),
    Column("created_at", DateTime, default=datetime.utcnow),
    Column("updated_at", DateTime, default=datetime.utcnow),
)


course_vectors = Table(
    "course_vectors",
    metadata,
    Column("id", Integer, primary_key=True),

    Column("course_id", Integer, ForeignKey("courses.id")),

    Column("embedding_vector", Text),

    Column("created_at", DateTime, default=datetime.utcnow),
    Column("updated_at", DateTime, default=datetime.utcnow),
)

enrollments = Table(
    "enrollments",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id")),
    Column("course_id", Integer, ForeignKey("courses.id")),
    Column("enrolled_at", DateTime, default=datetime.utcnow),
)