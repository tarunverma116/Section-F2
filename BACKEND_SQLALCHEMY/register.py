from flask import Flask, render_template, request, redirect, url_for, flash, session
from form import RegisterForm
from model.user import db, User

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret123'

# PostgreSQL connection (Mac Homebrew setup)
app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://tarunverma@localhost/testdb"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()
    print("Database tables created successfully ✅")


# ---------------- REGISTER ----------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        user = User(
            username=form.username.data,
            email=form.email.data,
            mobile=form.mobile.data
        )

        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash("Registration Successful! Please Login", "success")
        return redirect(url_for("login"))

    return render_template('register.html', form=form)


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):
            session["user"] = user.username
            flash("Login Successful ✅", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid Email or Password ❌", "error")
        return redirect(url_for("login"))

    return render_template("login.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html", username=session["user"])


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    flash("Logged out successfully ✅", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
