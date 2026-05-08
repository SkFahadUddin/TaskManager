from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone
from flask_login import (
    UserMixin, LoginManager, login_user,
    login_required, logout_user, current_user
)
from werkzeug.security import generate_password_hash, check_password_hash
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///Manager.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

login_manager = LoginManager(app)
login_manager.login_view = 'login'  # route name for login page


# =======================
# Models
# =======================

class User(UserMixin, db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    email    = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    name     = db.Column(db.String(100), nullable=False)


class Todo(db.Model):
    id      = db.Column(db.Integer, primary_key=True)
    task    = db.Column(db.String(500), nullable=False)
    added   = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    action  = db.Column(db.String(100), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    user    = db.relationship('User', backref='todos')

    def __repr__(self):
        return f'Todo({self.task}) added on {self.added}'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# =======================
# Auth routes
# =======================

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        error = None

        if not name or not email or not password:
            error = "Please fill in all fields."
        elif password != confirm:
            error = "Passwords do not match."
        elif User.query.filter_by(email=email).first():
            error = "Email already registered."

        if error:
            return render_template("register.html", error=error)

        hashed_pw = generate_password_hash(password)
        new_user = User(name=name, email=email, password=hashed_pw)
        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)
        return redirect(url_for('homepage'))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()
        error = None

        if user is None or not check_password_hash(user.password, password):
            error = "Invalid email or password."

        if error:
            return render_template("login.html", error=error)

        login_user(user)
        return redirect(url_for('homepage'))

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for('homepage'))


# =======================
# Main routes
# =======================

@app.route("/")
def homepage():
    return render_template("index.html")


@app.route('/firstpage', methods=['GET', 'POST'])
@login_required
def firstpage():
    if request.method == "POST":
        content = request.form.get('Content')
        if content and content.strip():
            new_todo = Todo(
                task=content.strip(),
                action="Not Done",
                user_id=current_user.id
            )
            db.session.add(new_todo)
            db.session.commit()
            return redirect(url_for('firstpage'))

    Alltodo = Todo.query.filter_by(user_id=current_user.id).all()
    return render_template("firstpage.html", Alltodo=Alltodo)


@app.route('/update/<int:id>', methods=['GET', 'POST'])
@login_required
def update(id):
    # ensure user can only edit their own task
    todo = Todo.query.filter_by(id=id, user_id=current_user.id).first_or_404()

    if request.method == 'POST':
        new_task = request.form.get('task', '').strip()
        if new_task:
            todo.task = new_task
            db.session.commit()
        return redirect(url_for('firstpage'))

    return render_template('update.html', todo=todo)


@app.route('/delete/<int:todo_id>', methods=['POST'])
@login_required
def delete_task(todo_id):
    # ensure user can only delete their own task
    todo = Todo.query.filter_by(id=todo_id, user_id=current_user.id).first_or_404()
    db.session.delete(todo)
    db.session.commit()
    return redirect(url_for('firstpage'))


@app.route("/contact", methods=["GET", "POST"])
def contactpage():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if email and message:
            print("New contact message:")
            print("Email:", email)
            print("Message:", message)
            return render_template("contact.html", success=True)

        return render_template("contact.html", success=False)

    return render_template("contact.html", success=False)


@app.route("/about")
def aboutpage():
    return render_template("about.html")


with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=False, port=3000)