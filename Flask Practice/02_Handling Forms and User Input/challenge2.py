from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/register", methods = ["GET", "POST"])
def registration_form():
    if request.method == "POST":
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        age = request.form['age']
        color = request.form['color']
        return render_template("welcome.html", username= username, email = email, password = password, age = age, color = color)

    return render_template("registration.html")

if __name__ == "__main__":
    app.run(debug = True)