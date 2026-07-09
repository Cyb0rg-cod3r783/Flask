from flask import Flask, render_template, flash, redirect

app = Flask(__name__)

app.secret_key = "33k23hk534k5454kh5khkh4k34" # You have to make a key for flashing messages

@app.route("/")
def hello_world():
    return render_template('index.html')

@app.route("/logout")
def logout():
    flash("You have been logged out!", "success")
    return render_template("logout.html")

app.run(debug = True)

