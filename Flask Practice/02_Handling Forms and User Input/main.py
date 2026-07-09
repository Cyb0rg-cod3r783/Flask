from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods = ["GET", "POST"])
def contact():
    if request.method == "POST":
    
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        with open("info.txt", "a") as file :
            file.write(f"{name}\n{email}\n{message}")
        return f"Thank you {name}! We received your message: {message}"

    return render_template("index.html")

app.run(debug = True)