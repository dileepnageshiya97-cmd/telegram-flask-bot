from flask import Blueprint, render_template
from app.models import User

web_bp = Blueprint('web', __name__)

@web_bp.route("/")
def home():
    return render_template("index.html")

@web_bp.route("/profile")
def profile():
    return render_template("profile.html")

@web_bp.route("/dashboard")
def dashboard():
    users = User.query.order_by(User.id.desc()).all()
    return render_template("dashboard.html", users=users)