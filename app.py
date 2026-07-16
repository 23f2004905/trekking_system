from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from flask_jwt_extended import (
    create_access_token, JWTManager, jwt_required, get_jwt_identity,
)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date, timedelta 
from functools import wraps
import os
import json
import csv
import io
from flask import Response
from flask_caching import Cache
from celery import Celery
from sqlalchemy import text, or_
from celery.schedules import crontab
from flask_mail import Mail, Message


app = Flask(__name__)

CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

app.config["JWT_SECRET_KEY"] = "your-secret-key"  
jwt = JWTManager(app)

app.config["CACHE_TYPE"] = "RedisCache"
app.config["CACHE_REDIS_HOST"] = "localhost"
app.config["CACHE_REDIS_PORT"] = 6379
app.config["CACHE_REDIS_DB"] = 0
app.config["CACHE_DEFAULT_TIMEOUT"] = 60 

cache = Cache(app)

app.config["MAIL_SERVER"] = "smtp.gmail.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_USE_TLS"] = True
app.config["MAIL_USERNAME"] = "nidziitm@gmail.com"      
app.config["MAIL_PASSWORD"] = "vpqo uvto xhbb ztrv" 
app.config["MAIL_DEFAULT_SENDER"] = "nidziitm@gmail.com"

mail = Mail(app)

def clear_cache():
    cache.clear()

def make_celery(flask_app):
    celery_app = Celery(
        flask_app.import_name,
        broker="redis://localhost:6379/0",
        backend="redis://localhost:6379/0",
    )

    celery_app.conf.update(
        timezone="Asia/Kolkata",
        enable_utc=True,
        beat_schedule={
            "daily-trek-reminder": {
                "task": "send_trek_reminders",
                "schedule": 30.0
            },
        },
    )

    class ContextTask(celery_app.Task):
        def __call__(self, *args, **kwargs):
            with flask_app.app_context():
                return self.run(*args, **kwargs)

    celery_app.Task = ContextTask
    return celery_app

celery = make_celery(app)


def hash_password(raw):
    return generate_password_hash(raw)


def verify_password(user, raw):
    stored = user.password or ""
    if not stored.startswith(("pbkdf2:", "scrypt:")):
        if stored == raw:
            user.password = generate_password_hash(raw)
            db.session.commit()
            return True
        return False
    return check_password_hash(stored, raw)


def current_user():
    identity = get_jwt_identity()
    if identity is None:
        return None
    return User.query.get(int(identity))


def role_required(*roles):
    def wrapper(fn):
        @wraps(fn)
        @jwt_required()
        def decorated(*args, **kwargs):
            user = current_user()
            if not user:
                return jsonify({"error": "Unauthorized"}), 401
            if user.status == "Blacklisted":
                return jsonify({"error": "Your account has been blacklisted"}), 403
            if roles and user.role not in roles:
                return jsonify({"error": "Forbidden: insufficient permissions"}), 403
            return fn(*args, **kwargs)
        return decorated
    return wrapper

@celery.task(name="send_trek_reminders")
def send_trek_reminders():

    open_treks = treaking_table.query.filter(
        treaking_table.status.in_(["Upcoming", "Open"])
    ).all()

    sent = 0

    for trek in open_treks:

        bookings = booking.query.filter_by(
            treaking_table_id=trek.id,
            status="Booked"
        ).all()

        for b in bookings:

            user = b.user

            msg = Message(
                subject=f"Reminder: {trek.name} starts soon!",
                recipients=[user.email],
                body=f"""
Hi {user.name},

This is a reminder for your upcoming trek.

Trek: {trek.name}
Location: {trek.location}
Start Date: {trek.start_date}
Difficulty: {trek.difficulty}
Duration: {trek.duration}

Have a great trek!

TrailScape Team
"""
            )

            mail.send(msg)

            sent += 1

    return f"Sent {sent} reminder(s)"
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    verified = db.Column(db.Boolean, default=False)
    active = db.Column(db.Boolean, default=True)
    phone = db.Column(db.String(20))
    dob = db.Column(db.String(20))
    gender = db.Column(db.String(20))
    qualification = db.Column(db.String(100))
    address = db.Column(db.Text)


class Staff(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    phone = db.Column(db.String(20))
    gender = db.Column(db.String(20))
    experience = db.Column(db.Integer)
    qualification = db.Column(db.String(100))
    salary = db.Column(db.Float)
    role = db.Column(db.String(50))
    joining_date = db.Column(db.String(20))
    address = db.Column(db.Text)
    active = db.Column(db.Boolean, default=True)
    user = db.relationship("User", backref="staff_profile", uselist=False)


class treaking_table(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    location = db.Column(db.String(100))
    slots = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default="Upcoming")
    duration = db.Column(db.String(50))
    difficulty = db.Column(db.String(20))
    start_date = db.Column(db.String(20))
    end_date = db.Column(db.String(20))
    pending_status = db.Column(db.String(20))
    coordinator_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    bookings = db.relationship("booking", backref="trek", cascade="all, delete-orphan")
    coordinator = db.relationship("User", foreign_keys=[coordinator_id], backref="assigned_treks")


class booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    treaking_table_id = db.Column(db.Integer, db.ForeignKey("treaking_table.id"), nullable=False)
    booking_date = db.Column(db.String(50))
    status = db.Column(db.String(20), default="Booked")
    payment_status = db.Column(db.String(20), default="Pending")
    user = db.relationship("User", backref="bookings")


# HELPERS
TREK_STATUS = ["Upcoming", "Ongoing","Completed"]

STAFF_STATUS_REQUESTS = ["Ongoing", "Completed"]

def get_current_user():
    user_id = get_jwt_identity()
    return User.query.get(int(user_id)) if user_id else None

def available_slots(trek):
    return max(0,trek.slots - count_active_bookings(trek.id))


def verify_role(user, role):
    if not user or user.role != role:
        return jsonify({"message": "Access denied"}), 403
    if not user.active:
        return jsonify({"message": "Account deactivated"}), 403
    return None


def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        err = verify_role(get_current_user(), "admin")
        if err:
            return err
        return fn(*args, **kwargs)
    return wrapper


def staff_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        err = verify_role(get_current_user(), "staff")
        if err:
            return err
        return fn(*args, **kwargs)
    return wrapper


def user_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        err = verify_role(get_current_user(), "user")
        if err:
            return err
        return fn(*args, **kwargs)
    return wrapper


def count_active_bookings(trek_id):

    return booking.query.filter(

        booking.treaking_table_id == trek_id,
        booking.status != "Cancelled").count()

def parse_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date() if date_str else None
    except (TypeError, ValueError):
        return None


def validate_trek(name, location, start_date, end_date, slots, trek_id=None, check_start_today=True):
    if not name or not location or not start_date or not end_date:
        return "Name, location, start date and end date are required"
    start, end = parse_date(start_date), parse_date(end_date)
    if not start or not end:
        return "Invalid date format (YYYY-MM-DD)"
    if check_start_today and start <= date.today():
        return "Trek start date must be after today"
    if end < start:
        return "End date must be on or after start date"
    try:
        slots = int(slots)
    except (TypeError, ValueError):
        return "Slots must be a valid number"
    if slots <= 0:
        return "Trek must have at least 1 slot"
    if trek_id and slots < count_active_bookings(trek_id):
        return f"Cannot reduce slots below current bookings ({count_active_bookings(trek_id)})"
    dup = treaking_table.query.filter(
        db.func.lower(treaking_table.name) == name.lower().strip(),
        db.func.lower(treaking_table.location) == location.lower().strip(),
        treaking_table.start_date == start_date
    )
    if trek_id:
        dup = dup.filter(treaking_table.id != trek_id)
    if dup.first():
        return "A trek with the same name, location and start date already exists"
    return None


def validate_slots_only(slots, trek_id):
    try:
        slots = int(slots)
    except (TypeError, ValueError):
        return None, "Slots must be a valid number"
    if slots <= 0:
        return None, "Trek must have at least 1 slot"
    booked = count_active_bookings(trek_id)
    if slots < booked:
        return None, f"Cannot reduce slots below current bookings ({booked})"
    return slots, None


def staff_conflict(coordinator_id, start_date, end_date, exclude_id=None):
    if not coordinator_id or not start_date or not end_date:
        return None
    start, end = parse_date(start_date), parse_date(end_date)
    if not start or not end:
        return None
    q = treaking_table.query.filter_by(coordinator_id=coordinator_id)
    if exclude_id:
        q = q.filter(treaking_table.id != exclude_id)
    for other in q.all():
        o_start, o_end = parse_date(other.start_date), parse_date(other.end_date)
        if o_start and o_end and start <= o_end and o_start <= end:
            return other
    return None


def trek_to_dict(trek, user_id=None):
    booked = count_active_bookings(trek.id)
    data = {
        "id": trek.id, "name": trek.name, "location": trek.location,
        "slots": trek.slots, "available_slots": max(trek.slots - booked, 0),
        "status": trek.status, "duration": trek.duration, "difficulty": trek.difficulty,
        "start_date": trek.start_date, "end_date": trek.end_date,
        "pending_status": trek.pending_status,
        "coordinator_id": trek.coordinator_id,
        "coordinator_name": trek.coordinator.name if trek.coordinator else None,
    }
    if user_id:
        data["already_booked"] = booking.query.filter_by(
            user_id=user_id, treaking_table_id=trek.id, status="Booked"
        ).first() is not None
    return data


def booking_to_dict(b):
    return {
        "id": b.id,
        "user": b.user.name if b.user else "",
        "user_id": b.user_id,
        "trek": b.trek.name if b.trek else "",
        "trek_id": b.treaking_table_id,
        "booking_date": str(b.booking_date) if b.booking_date else "",
        "status": b.status,
        "payment_status": b.payment_status,
    }


def apply_search(query, model, search, text_fields):
    if not search:
        return query
    if search.isdigit():
        return query.filter(model.id == int(search))
    filters = [getattr(model, f).ilike(f"%{search}%") for f in text_fields]
    return query.filter(or_(*filters))


def filter_treks_by_search(query, search):
    if not search:
        return query
    if search.isdigit():
        return query.filter(treaking_table.id == int(search))
    return query.filter(or_(
        treaking_table.name.ilike(f"%{search}%"),
        treaking_table.location.ilike(f"%{search}%"),
        treaking_table.difficulty.ilike(f"%{search}%"),
    ))


def get_popular_treks(limit=5):
    popular = []
    for t in treaking_table.query.all():
        popular.append({"name": t.name, "bookings": count_active_bookings(t.id)})
    for i in range(len(popular)):
        for j in range(i + 1, len(popular)):
            if popular[j]["bookings"] > popular[i]["bookings"]:
                popular[i], popular[j] = popular[j], popular[i]
    return popular[:limit]

# AUTH
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Trailscape Trekking Management System API"}), 200


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username, password = data.get("username"), data.get("password")
    if not username or not password:
        return jsonify({"message": "Username and password are required"}), 400
    user = User.query.filter_by(username=username).first() or User.query.filter_by(email=username).first()
    if not user or not check_password_hash(user.password, password):
        return jsonify({"message": "Invalid username or password"}), 401
    if not user.active:
        return jsonify({"message": "Your account has been deactivated"}), 403
    token = create_access_token(identity=str(user.id), additional_claims={"role": user.role})
    return jsonify({
        "message": "Login successful",
        "user": {"id": user.id, "name": user.name, "email": user.email, "username": user.username, "role": user.role},
        "token": token, "role": user.role,
    }), 200


@app.route("/register", methods=["POST"])
def register():
    data = request.get_json() or {}
    name = data.get("name") or data.get("fullname")
    username, email, password = data.get("username"), data.get("email"), data.get("password")
    if not all([name, username, email, password]):
        return jsonify({"message": "All fields are required"}), 400
    if User.query.filter((User.email == email) | (User.username == username)).first():
        return jsonify({"message": "User already exists"}), 400
    user = User(
        name=name, username=username, email=email,
        password=generate_password_hash(password), role="user",
        phone=data.get("phone"), dob=data.get("dob"), gender=data.get("gender"),
        qualification=data.get("qualification"), address=data.get("address"),
        verified=True, active=True,
    )
    db.session.add(user)
    db.session.commit()
    clear_cache()
    return jsonify({"message": "Registration successful"}), 201


@app.route("/profile", methods=["GET", "PUT"])
@jwt_required()
def profile():
    user = get_current_user()
    if not user:
        return jsonify({"message": "User not found"}), 404
    if request.method == "GET":
        return jsonify({
            "id": user.id, "name": user.name, "username": user.username, "email": user.email,
            "phone": user.phone, "dob": user.dob, "gender": user.gender,
            "qualification": user.qualification, "address": user.address, "role": user.role,
        }), 200
    data = request.get_json() or {}
    for field in ("name", "phone", "dob", "gender", "qualification", "address"):
        if data.get(field):
            setattr(user, field, data.get(field))
    if data.get("password"):
        user.password = generate_password_hash(data.get("password"))
    db.session.commit()
    return jsonify({"message": "Profile updated successfully"}), 200


# ADMIN DASHBOARD
@app.route("/dashboard", methods=["GET"])
@admin_required
@cache.cached(timeout=60)
def dashboard():
    recent = booking.query.order_by(booking.id.desc()).limit(5).all()
    return jsonify({
        "stats": {
            "totalTreks": treaking_table.query.count(),
            "totalStaff": Staff.query.count(),
            "totalUsers": User.query.filter_by(role="user").count(),
            "totalBookings": booking.query.count(),
        },
        "bookings": [booking_to_dict(b) for b in recent],
        "popularTreks": get_popular_treks(),
    }), 200
    
# STAFF MANAGEMENT 
@app.route("/staff", methods=["GET"])
@admin_required
def get_staff():
    query = apply_search(Staff.query, Staff, request.args.get("search", ""), ["name", "email"])
    return jsonify([{
        "id": s.id, "user_id": s.user_id, "name": s.name, "email": s.email,
        "phone": s.phone, "role": s.role, "active": s.active,
    } for s in query.all()]), 200


@app.route("/add_staff", methods=["POST"])
@admin_required
def add_staff():
    data = request.get_json() or {}
    name, username, email, phone, password, role = (
        data.get("name"), data.get("username"), data.get("email"),
        data.get("phone"), data.get("password"), data.get("role"),
    )
    if not all([name, username, email, phone, password, role]):
        return jsonify({"message": "Required fields are missing"}), 400
    if User.query.filter((User.email == email) | (User.username == username)).first():
        return jsonify({"message": "Staff already exists"}), 400
    new_user = User(
        name=name, username=username, email=email,
        password=generate_password_hash(password), role="staff", verified=True, active=True,
    )
    db.session.add(new_user)
    db.session.flush()
    db.session.add(Staff(
        user_id=new_user.id, name=name, email=email, phone=phone, role=role,
        gender=data.get("gender"), experience=data.get("experience"),
        qualification=data.get("qualification"), salary=data.get("salary"),
        joining_date=data.get("joining_date"), address=data.get("address"), active=True,
    ))
    db.session.commit()
    return jsonify({"message": "Staff added successfully"}), 201

@app.route("/staff/<int:staff_id>", methods=["PUT"])
@admin_required
def update_staff(staff_id):

    staff = Staff.query.get(staff_id)

    if not staff:
        return jsonify({"message": "Staff not found"}), 404

    data = request.get_json() or {}

    staff.name = data.get("name", staff.name)
    staff.phone = data.get("phone", staff.phone)
    staff.gender = data.get("gender", staff.gender)
    staff.experience = data.get("experience", staff.experience)
    staff.qualification = data.get("qualification", staff.qualification)
    staff.salary = data.get("salary", staff.salary)
    staff.address = data.get("address", staff.address)

    db.session.commit()

    return jsonify({
        "message": "Staff updated successfully"
    }), 200

@app.route("/staff/<int:staff_id>", methods=["DELETE"])
@admin_required
def delete_staff(staff_id):
    member = Staff.query.get(staff_id)
    if not member:
        return jsonify({"message": "Staff not found"}), 404
    user = User.query.get(member.user_id)
    if user:
        db.session.delete(user)
    db.session.delete(member)
    db.session.commit()
    return jsonify({"message": "Staff deleted successfully"}), 200


@app.route("/staff/<int:staff_id>/deactivate", methods=["PUT"])
@admin_required
def deactivate_staff(staff_id):
    member = Staff.query.get(staff_id)
    if not member:
        return jsonify({"message": "Staff not found"}), 404
    member.active = False
    user = User.query.get(member.user_id)
    if user:
        user.active = False
    db.session.commit()
    return jsonify({"message": "Staff deactivated successfully"}), 200


# EXPORT TREKS
@app.route("/export/treks", methods=["GET"])
@admin_required
def export_treks():

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Trek Name",
        "Location",
        "Duration",
        "Difficulty",
        "Status",
        "Total Slots",
        "Booked",
        "Available Slots",
        "Start Date",
        "End Date"
    ])

    treks = treaking_table.query.all()

    for trek in treks:

        booked = booking.query.filter_by(
            treaking_table_id=trek.id
        ).count()

        available = trek.slots - booked

        writer.writerow([
            trek.id,
            trek.name,
            trek.location,
            trek.duration,
            trek.difficulty,
            trek.status,
            trek.slots,
            booked,
            available,
            trek.start_date,
            trek.end_date
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=treks.csv"
        }
    )

# EXPORT STAFF
@app.route("/export/staff", methods=["GET"])
@admin_required
def export_staff():

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "ID",
        "Name",
        "Email",
        "Phone",
        "Gender",
        "Qualification",
        "Experience (Years)",
        "Salary",
        "Joining Date",
        "Assigned Treks",
        "Status"
    ])

    staff_members = Staff.query.all()

    for s in staff_members:

        assigned_treks = treaking_table.query.filter_by(
            coordinator_id=s.id
        ).count()

        writer.writerow([
            s.id,
            s.name,
            s.email,
            s.phone,
            s.gender,
            s.qualification,
            s.experience,
            s.salary,
            s.joining_date,
            assigned_treks,
            "Active" if s.active else "Inactive"
        ])

    output.seek(0)

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=staff.csv"
        }
    )

# EXPORT USERS
@app.route("/export/users", methods=["GET"])
@admin_required
def export_users():

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Name",
        "Username",
        "Email",
        "Role"
    ])

    users = User.query.filter_by(role="user").all()

    for u in users:

        writer.writerow([
        u.name,
        u.username,
        u.email,
        len(u.bookings)
    ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=users.csv"
        }
    )
    
@app.route("/export/bookings", methods=["GET"])
@admin_required
def export_bookings():

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Booking ID",
        "Trek",
        "Location",
        "Trekker",
        "Booking Date",
        "Booking Status",
        "Payment Status"
    ])

    bookings = booking.query.all()

    for b in bookings:

        writer.writerow([
            b.id,
            b.trek.name,
            b.trek.location,
            b.user.name,
            b.booking_date,
            b.status,
            b.payment_status
        ])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=bookings.csv"
        }
    )

@app.route("/bookings", methods=["GET"])
@admin_required
def get_all_bookings():

    search = request.args.get("search", "").strip().lower()

    bookings = booking.query.order_by(booking.id.desc()).all()

    result = []

    for b in bookings:

        user_name = b.user.name if b.user else ""
        trek_name = b.trek.name if b.trek else ""

        if search:
            if (
                search not in user_name.lower()
                and search not in trek_name.lower()
                and search not in str(b.id)
            ):
                continue

        result.append({
            "id": b.id,
            "user": user_name,
            "trek": trek_name,
            "booking_date": b.booking_date,
            "status": b.status,
            "payment_status": b.payment_status
        })

    return jsonify(result), 200


@app.route("/bookings/<int:booking_id>", methods=["PUT"])
@admin_required
def update_booking_status(booking_id):

    data = request.get_json()

    booking_obj = booking.query.get(booking_id)

    if not booking_obj:
        return jsonify({
            "message": "Booking not found."
        }), 404

    new_status = data.get("status")

    if new_status not in ["Booked", "Cancelled", "Completed"]:
        return jsonify({
            "message": "Invalid status."
        }), 400

    booking_obj.status = new_status

    db.session.commit()
    clear_cache()

    return jsonify({
        "message": "Booking updated successfully."
    }), 200
# USER MANAGEMENT 
@app.route("/users", methods=["GET"])
@admin_required
def get_users():
    query = User.query.filter_by(role="user")
    query = apply_search(query, User, request.args.get("search", ""), ["name", "email"])
    return jsonify([{
        "id": u.id, "name": u.name, "email": u.email,
        "username": u.username, "role": u.role, "active": u.active,
    } for u in query.all()]), 200
    
@app.route("/users/<int:user_id>", methods=["DELETE"])
@admin_required
def delete_user(user_id):

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found."
        }), 404

    if user.role == "admin":
        return jsonify({
            "message": "Admin cannot be deleted."
        }), 400

    db.session.delete(user)
    db.session.commit()
    clear_cache()

    return jsonify({
        "message": "User deleted successfully."
    }), 200


@app.route("/users/<int:user_id>/deactivate", methods=["PUT"])
@admin_required
def deactivate_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"message": "User not found"}), 404
    user.active = False
    db.session.commit()
    return jsonify({"message": "User deactivated successfully"}), 200

@app.route("/users/<int:user_id>/activate", methods=["PUT"])
@admin_required
def activate_user(user_id):

    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    user.active = True

    db.session.commit()
    clear_cache()

    return jsonify({
        "message": "User activated successfully"
    }), 200

# TREKS
@app.route("/add_trek", methods=["POST"])
@admin_required
def add_trek():
    data = request.get_json() or {}
    name = data.get("name") or data.get("trek_name")
    location, duration = data.get("location"), data.get("duration")
    slots, difficulty = data.get("slots"), data.get("difficulty")
    start_date, end_date = data.get("start_date"), data.get("end_date")
    coordinator_id = data.get("coordinator_id")
    error = validate_trek(name, location, start_date, end_date, slots)
    if error:
        return jsonify({"message": error}), 400
    if not difficulty:
        return jsonify({"message": "Difficulty is required"}), 400
    conflict = staff_conflict(coordinator_id, start_date, end_date)
    if conflict:
        return jsonify({"message": f"Staff already assigned to overlapping trek '{conflict.name}'"}), 400
    trek = treaking_table(
        name=name, location=location, duration=duration, slots=int(slots),
        difficulty=difficulty, start_date=start_date, end_date=end_date,
        coordinator_id=coordinator_id or None, status=data.get("status", "Upcoming"),
    )
    db.session.add(trek)
    db.session.commit()
    return jsonify({"message": "Trek added successfully"}), 201


@app.route("/treks", methods=["GET"])
@jwt_required()

def get_treks():

    search = request.args.get("search", "").strip()

    location = request.args.get("location", "").strip()

    difficulty = request.args.get("difficulty", "").strip()

    status = request.args.get("status", "").strip()

    query = treaking_table.query

    if search:
        query = query.filter(
            treaking_table.name.ilike(f"%{search}%")
        )

    if location:
        query = query.filter_by(location=location)

    if difficulty:
        query = query.filter_by(difficulty=difficulty)

    if status:
        query = query.filter_by(status=status)

    treks = query.all()

    result = []

    for trek in treks:

        booked = booking.query.filter_by(
            treaking_table_id=trek.id
        ).count()

        result.append({

    "id": trek.id,
    "name": trek.name,
    "location": trek.location,
    "duration": trek.duration,
    "difficulty": trek.difficulty,
    "status": trek.status,
    "pending_status": trek.pending_status,      # <-- ADD THIS
    "start_date": trek.start_date,
    "end_date": trek.end_date,
    "slots": trek.slots,
    "participants": booked,
    "available_slots": max(0, trek.slots - booked),
    "coordinator_id": trek.coordinator_id,      # optional but useful
    "coordinator_name": trek.coordinator.name if trek.coordinator else None

})
    return jsonify(result)

@app.route("/book/<int:trek_id>", methods=["POST"])
@jwt_required()
def book_trek(trek_id):

    user_id = get_jwt_identity()

    trek = treaking_table.query.get(trek_id)

    if not trek:
        return jsonify({
            "message": "Trek not found"
        }), 404

    if trek.status != "Upcoming":
        return jsonify({
            "message": "Booking is allowed only for upcoming treks."
        }), 400

    already = booking.query.filter_by(
        user_id=user_id,
        treaking_table_id=trek_id
    ).first()

    if already:
        return jsonify({
            "message": "You have already booked this trek."
        }), 400

    booked = booking.query.filter_by(
        treaking_table_id=trek_id
    ).count()

    if booked >= trek.slots:
        return jsonify({
            "message": "No slots available."
        }), 400

    new_booking = booking(
        user_id=user_id,
        treaking_table_id=trek_id,
        booking_date=datetime.now().strftime("%d-%m-%Y"),
        status="Booked",
        payment_status="Pending"
    )

    db.session.add(new_booking)
    db.session.commit()
    clear_cache()

    return jsonify({
        "message": "Trek booked successfully."
    }), 201


@app.route("/my_bookings", methods=["GET"])
@jwt_required()
def my_bookings():

    user_id = get_jwt_identity()

    bookings = booking.query.filter_by(
        user_id=user_id
    ).all()

    result = []

    for b in bookings:

        result.append({

    "id": b.id,

    "trek_id": b.treaking_table_id,

    "trek": b.trek.name,

    "location": b.trek.location,

    "booking_date": b.booking_date,

    "status": b.status,

    "payment_status": b.payment_status

})

    return jsonify(result)

@app.route("/booking/<int:booking_id>/cancel", methods=["PUT"])
@jwt_required()
def cancel_booking(booking_id):

    user_id = get_jwt_identity()

    booking_obj = booking.query.filter_by(
        id=booking_id,
        user_id=user_id
    ).first()

    if not booking_obj:
        return jsonify({
            "message": "Booking not found."
        }),404

    if booking_obj.status != "Booked":
        return jsonify({
            "message":"Booking cannot be cancelled."
        }),400

    booking_obj.status = "Cancelled"

    db.session.commit()
    clear_cache()

    return jsonify({
        "message":"Booking cancelled successfully."
    })

@app.route("/trek/<int:trek_id>", methods=["GET"])
@jwt_required()
def trek_details(trek_id):

    trek = treaking_table.query.get(trek_id)

    if not trek:

        return jsonify({
            "message":"Trek not found"
        }),404

    booked = booking.query.filter_by(
        treaking_table_id=trek.id
    ).count()

    return jsonify({

        "id": trek.id,

        "name": trek.name,

        "location": trek.location,

        "duration": trek.duration,

        "difficulty": trek.difficulty,

        "status": trek.status,

        "start_date": trek.start_date,

        "end_date": trek.end_date,

        "slots": trek.slots,

        "available_slots": trek.slots-booked

    })


@app.route("/treks/<int:trek_id>", methods=["PUT"])
@admin_required
def update_trek(trek_id):
    trek = treaking_table.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    data = request.get_json() or {}
    name = data.get("name", trek.name)
    location = data.get("location", trek.location)
    start_date = data.get("start_date", trek.start_date)
    end_date = data.get("end_date", trek.end_date)
    slots = data.get("slots", trek.slots)
    check_start = not data.get("start_date") or data.get("start_date") != trek.start_date
    error = validate_trek(name, location, start_date, end_date, slots, trek_id=trek_id, check_start_today=check_start)
    if error:
        return jsonify({"message": error}), 400
    coordinator_id = data.get("coordinator_id", trek.coordinator_id) if "coordinator_id" in data else trek.coordinator_id
    conflict = staff_conflict(coordinator_id, start_date, end_date, exclude_id=trek_id)
    if conflict:
        return jsonify({"message": f"Staff already assigned to overlapping trek '{conflict.name}'"}), 400
    for field in ("name", "location", "duration", "start_date", "end_date", "difficulty"):
        if data.get(field):
            setattr(trek, field, data.get(field))
    if data.get("slots") is not None:
        trek.slots = int(slots)
    if data.get("status"):
        trek.status = data.get("status")
        trek.pending_status = None
    if "coordinator_id" in data:
        trek.coordinator_id = data.get("coordinator_id")
    db.session.commit()
    clear_cache()
    return jsonify({"message": "Trek updated successfully"}), 200


@app.route("/treks/<int:trek_id>", methods=["DELETE"])
@admin_required
def delete_trek(trek_id):
    trek = treaking_table.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    booking.query.filter_by(treaking_table_id=trek_id).delete()
    db.session.delete(trek)
    db.session.commit()
    clear_cache()
    return jsonify({"message": "Trek and all related bookings deleted successfully"}), 200

@app.route("/treks/<int:trek_id>/approve-status", methods=["PUT"])
@admin_required
def approve_trek_status(trek_id):

    trek = treaking_table.query.get(trek_id)

    if not trek or not trek.pending_status:
        return jsonify({"message": "No pending status change to approve"}), 400

    trek.status = trek.pending_status
    trek.pending_status = None

    # If trek is cancelled, update all bookings
    if trek.status == "Cancelled":

        bookings = booking.query.filter_by(
            treaking_table_id=trek.id
        ).all()

        for b in bookings:

            b.status = "Cancelled"

            if b.payment_status == "Paid":
                b.payment_status = "Refunded"

    db.session.commit()

    return jsonify({
        "message": "Trek status change approved",
        "status": trek.status
    }), 200


@app.route("/treks/<int:trek_id>/reject-status", methods=["PUT"])
@admin_required
def reject_trek_status(trek_id):
    trek = treaking_table.query.get(trek_id)
    if not trek or not trek.pending_status:
        return jsonify({"message": "No pending status change to reject"}), 400
    rejected = trek.pending_status
    trek.pending_status = None
    db.session.commit()
    return jsonify({"message": f"Status change to '{rejected}' rejected", "status": trek.status}), 200

# STAFF DASHBOARD
@app.route("/staff/dashboard", methods=["GET"])
@staff_required
@cache.cached(timeout=60)
def staff_dashboard():
    user = get_current_user()
    query = treaking_table.query.filter_by(coordinator_id=user.id)
    search = request.args.get("search", "")
    if search:
        if search.isdigit():
            query = query.filter(treaking_table.id == int(search))
        else:
            query = query.filter(or_(
                treaking_table.name.ilike(f"%{search}%"),
                treaking_table.location.ilike(f"%{search}%"),
            ))
    trek_data = []
    for t in query.all():
        participants = booking.query.filter_by(treaking_table_id=t.id).filter(
            booking.status.in_(["Booked", "Completed"])
        ).count()
        trek_data.append({**trek_to_dict(t), "participants": participants})
    return jsonify({"assigned_treks": trek_data, "total_treks": len(trek_data)}), 200



@app.route("/staff/treks/<int:trek_id>/participants", methods=["GET"])
@staff_required
def staff_participants(trek_id):
    user = get_current_user()
    trek = treaking_table.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    if trek.coordinator_id != user.id:
        return jsonify({"message": "You are not assigned to this trek"}), 403
    bookings = booking.query.filter_by(treaking_table_id=trek_id).all()
    return jsonify([booking_to_dict(b) for b in bookings]), 200


@app.route("/staff/treks/<int:trek_id>/slots", methods=["PUT"])
@staff_required
def update_trek_slots(trek_id):
    user = get_current_user()
    trek = treaking_table.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    if trek.coordinator_id != user.id:
        return jsonify({"message": "You are not assigned to this trek"}), 403
    data = request.get_json() or {}
    if data.get("slots") is None:
        return jsonify({"message": "Slots required"}), 400
    slots, error = validate_slots_only(data.get("slots"), trek_id)
    if error:
        return jsonify({"message": error}), 400
    trek.slots = slots
    db.session.commit()
    return jsonify({"message": "Slots updated successfully"}), 200


@app.route("/staff/treks/<int:trek_id>/status", methods=["PUT"])
@staff_required
def update_trek_status(trek_id):
    user = get_current_user()
    trek = treaking_table.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    if trek.coordinator_id != user.id:
        return jsonify({"message": "You are not assigned to this trek"}), 403
    status = (request.get_json() or {}).get("status")
    if status not in STAFF_STATUS_REQUESTS:
        return jsonify({"message": "Staff can only request Ongoing or Completed status"}), 400
    trek.pending_status = status
    db.session.commit()
    return jsonify({
        "message": f"Status change to '{status}' submitted for admin approval",
        "pending_status": status,
    }), 200

@app.route("/staff/profile", methods=["GET"])
@staff_required
@cache.cached(timeout=120)
def staff_profile():

    current_user_id = get_jwt_identity()

    user = User.query.get(current_user_id)

    if not user:
        return jsonify({"message": "User not found"}), 404

    if user.role != "staff":
        return jsonify({"message": "Unauthorized"}), 403

    staff = Staff.query.filter_by(user_id=current_user_id).first()

    if not staff:
        return jsonify({"message": "Staff profile not found"}), 404

    assigned_treks = treaking_table.query.filter_by(
        coordinator_id=current_user_id
    ).count()

    return jsonify({

        "id": staff.id,
        "name": staff.name,
        "email": staff.email,
        "phone": staff.phone,
        "gender": staff.gender,
        "experience": staff.experience,
        "qualification": staff.qualification,
        "joining_date": staff.joining_date,
        "address": staff.address,
        "assigned_treks": assigned_treks

    }), 200

@app.route("/booking/<int:booking_id>/pay", methods=["PUT"])
@jwt_required()
def pay_booking(booking_id):

    user_id = get_jwt_identity()

    booking_obj = booking.query.filter_by(
        id=booking_id,
        user_id=user_id
    ).first()

    if not booking_obj:
        return jsonify({"message":"Booking not found"}),404

    if booking_obj.payment_status == "Paid":
        return jsonify({"message":"Already paid"}),400

    booking_obj.payment_status = "Paid"

    db.session.commit()

    return jsonify({
        "message":"Payment successful"
    })
    
    
# SEED DATA
def seed_default_admin():
    if User.query.filter_by(email="admin@gmail.com").first():
        return
    db.session.add(User(
        name="Admin", username="admin", email="admin@gmail.com",
        password=generate_password_hash("admin123"), role="admin", verified=True, active=True,
    ))
    db.session.commit()
    print("Default admin created - username: admin, password: admin123")


if __name__ == "__main__":
    
    with app.app_context():
        db.create_all()
        os.makedirs("exports", exist_ok=True)
        seed_default_admin()
    app.run(debug=True, host="127.0.0.1",
        port=5000)
