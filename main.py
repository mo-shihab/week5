from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from app.db import engine
from app.models import users, skills, user_skills, courses, enrollments, metadata
from datetime import datetime
import bcrypt

app = Flask(__name__, static_folder="static", template_folder="templates")
CORS(app)
app.config["JWT_SECRET_KEY"] = "93be3fc63ac16520adb914f651842c45da1a68570940be69bdca37e0e5d5335e"
jwt = JWTManager(app)


metadata.create_all(engine)

# ── Pages ────────────────────────────────────────────────────────

@app.route("/")
def home():
    return redirect(url_for("login_page"))

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/courses")
def courses_page():
    return render_template("courses.html")

@app.route("/course-details")
def course_details_page():
    return render_template("coursedetails.html")

@app.route("/recommendations")
def recommendations_page():
    return render_template("recommendations.html")

@app.route("/profile")
def profile_page():
    return render_template("profile.html")

# ── Auth API ─────────────────────────────────────────────────────

@app.route("/api/register", methods=["POST"])
def register():
    data     = request.get_json()
    username = data.get("username", "").strip()
    email    = data.get("email", "").strip()

    if not username:
        return jsonify({"error": "Username is required."}), 400

    with engine.connect() as conn:
        existing = conn.execute(users.select().where(users.c.username == username)).first()
        if existing:
            return jsonify({"error": "Username already exists."}), 400

        result = conn.execute(users.insert().values(
            username   = username,
            email      = email,
            password   = bcrypt.hashpw(data.get("password", "").encode(), bcrypt.gensalt()).decode(),
            phone      = data.get("phone", ""),
            age        = data.get("age") or None,
            major      = data.get("major", ""),
            created_at = datetime.utcnow(),
            updated_at = datetime.utcnow(),
        ))
        user_id = result.inserted_primary_key[0]

        for skill_name in data.get("skills", []):
            skill_row = conn.execute(skills.select().where(skills.c.name == skill_name)).first()
            if skill_row:
                skill_id = skill_row.id
            else:
                sr = conn.execute(skills.insert().values(
                    name       = skill_name,
                    created_at = datetime.utcnow(),
                    updated_at = datetime.utcnow(),
                ))
                skill_id = sr.inserted_primary_key[0]

            conn.execute(user_skills.insert().values(
                user_id           = user_id,
                skill_id          = skill_id,
                proficiency_level = "beginner",
                created_at        = datetime.utcnow(),
                updated_at        = datetime.utcnow(),
            ))
        conn.commit()

    access_token = create_access_token(identity=str(user_id))
    return jsonify({"message": "Registered successfully!", "username": username, "token": access_token}), 201


@app.route("/api/login", methods=["POST"])
def login():
    data     = request.get_json()
    username = data.get("username", "").strip()
    password = data.get("password", "")

    with engine.connect() as conn:
        user = conn.execute(users.select().where(users.c.username == username)).first()
        if not user or not bcrypt.checkpw(password.encode() , user.password.encode()):
            return jsonify({"error": "Invalid username or password."}), 401
        access_token =create_access_token(identity = str(user.id))    

    return jsonify({"message": "Login successful!", "username": username, "token": access_token}), 200

@app.route("/api/profile", methods=["GET"])
@jwt_required()
def profile():
    username = request.args.get("username", "")

    with engine.connect() as conn:
        user = conn.execute(users.select().where(users.c.username == username)).first()
        if not user:
            return jsonify({"error": "User not found."}), 404

        user_skill_rows = conn.execute(
            user_skills.select().where(user_skills.c.user_id == user.id)
        ).fetchall()

        skill_names = []
        for row in user_skill_rows:
            skill = conn.execute(skills.select().where(skills.c.id == row.skill_id)).first()
            if skill:
                skill_names.append(skill.name)

    return jsonify({
        "username": user.username,
        "email":    user.email,
        "phone":    user.phone,
        "age":      user.age,
        "major":    user.major,
        "skills":   skill_names,
    }), 200

# ── Courses API ──────────────────────────────────────────────────

@app.route("/api/courses", methods=["GET"])
def get_courses():
    with engine.connect() as conn:
        result = conn.execute(courses.select()).fetchall()
        courses_list = [
            {
                "id":                str(row.id),
                "title":             row.title,
                "description":       row.description,
                "instructor":        row.instructor,
                "skill_requirements": row.skill_requirements,
            }
            for row in result
        ]
    return jsonify(courses_list), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    with engine.connect() as conn:
        row = conn.execute(courses.select().where(courses.c.id == course_id)).first()
        if not row:
            return jsonify({"error": "Course not found."}), 404
        return jsonify({
            "id":                row.id,
            "title":             row.title,
            "description":       row.description,
            "instructor":        row.instructor,
            "skill_requirements": row.skill_requirements,
        }), 200


@app.route("/api/enroll", methods=["POST"])
@jwt_required()
def enroll():
    data     = request.get_json()
    course   = data.get("course")
    username = data.get("username", "guest")
    # TODO: Save enrollment to a enrollments table
    return jsonify({"message": f"{username} enrolled in '{course}' successfully!"}), 200


@app.route("/api/recommendations", methods=["GET"])
@jwt_required()
def recommendations():
    username = request.args.get("username", "")

    with engine.connect() as conn:
        user = conn.execute(users.select().where(users.c.username == username)).first()
        all_courses = conn.execute(courses.select()).fetchall()

        if not user:
            return jsonify([{"id": r.id, "title": r.title, "description": r.description} for r in all_courses]), 200

        user_skill_rows = conn.execute(
            user_skills.select().where(user_skills.c.user_id == user.id)
        ).fetchall()

        skill_names = []
        for row in user_skill_rows:
            skill = conn.execute(skills.select().where(skills.c.id == row.skill_id)).first()
            if skill:
                skill_names.append(skill.name.lower())

        # Match courses whose skill_requirements overlap with user skills
        recs = [
            {"id": r.id, "title": r.title, "description": r.description, "instructor": r.instructor}
            for r in all_courses
            if any(s in (r.skill_requirements or "").lower() for s in skill_names)
        ] or [
            {"id": r.id, "title": r.title, "description": r.description, "instructor": r.instructor}
            for r in all_courses
        ]

    return jsonify(recs), 200


if __name__ == "__main__":
    app.run(debug=True)