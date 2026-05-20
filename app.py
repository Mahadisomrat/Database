from flask import Flask, render_template, request, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = "আমার_গোপন_চাবি"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"

db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    classe = db.Column(db.String(50))
    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        classe = request.form["classe"]
        username = request.form["username"]
        password = request.form["password"]
        existing = Student.query.filter_by(username=username).first()
        if existing:
            return render_template("register.html", error="এই username আগেই আছে!")
        student = Student(name=name, age=age, classe=classe, username=username, password=password)
        db.session.add(student)
        db.session.commit()
        return redirect(url_for("login"))
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        student = Student.query.filter_by(username=username, password=password).first()
        if student:
            session["username"] = username
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="username বা password ভুল!")
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "username" in session:
        return render_template("dashboard.html", username=session["username"])
    return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("home"))

app.run(debug=True)