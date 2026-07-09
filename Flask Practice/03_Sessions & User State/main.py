# Right now, when a user submits your registration form, the data disappears once they navigate to another page. Sessions let you remember user information across multiple pages!
# What are Sessions?
# Sessions store data on the server for each individual user. Think of it like giving each user a temporary "locker" where you can store their information.

from flask import Flask, render_template, request, session , redirect, url_for

app = Flask(__name__)

app.secret_key = "helloworldhowareyou"

@app.route("/login", methods = ["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        session['username'] = username
        session['logged_int'] = True
        return redirect(url_for('dashboard'))
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if 'logged_in' in session and session['logged_int']:
        username = session['username']
        return f"Welcome to your dashboard, {username}!"
    else:
        return redirect(url_for('login'))
app.run(debug = True)

@app.route('/logout')
def logout():
    session.clear()
    return "You have been logged out successfully!"