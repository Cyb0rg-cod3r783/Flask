from flask import Flask, render_template, request, redirect, session, url_for, flash

app = Flask(__name__)

app.secret_key  = "helloworldhowareyou"

@app.route("/", methods = ["GET", "POST"])
def registration():
    if request.method == "POST":
        username = request.form["username"]
        age = request.form["age"]
        password = request.form["password"]
        email = request.form["email"]

        if not username or not password or not age or not email:
            flash("Plese fill in all required feilds.", "faliure")
            return render_template("registration.html")

        session['username'] = username
        session['age'] = age
        session['password'] = password
        session['email'] = email
        session['logged_in'] = True

        return redirect(url_for("dashboard"))
    return render_template("registration.html")


@app.route('/dashboard')
def dashboard():
    if not session.get("logged_in", False):
        flash("Please register first!", "failed")
        return redirect(url_for("registration"))
    
    else:
        user_data = {
            'username' : session['username'],
            'age' : session['age'],
            'password' : session['password'],
            'email' : session['email'],
        }
    flash("You have registered successfully!!", "success")
    return render_template("dashboard.html", user_data = user_data)

@app.route('/logout')
def logout():
    username = session.get('username')
    session.clear()
    flash(f"Goodbye {username}! You have been logged out successfully.", "success")
    return redirect(url_for("registration"))

app.run(debug = True)