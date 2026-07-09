from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    marks = {
        "John" : 45,
        "Tejas": 78,
        "Soham": 100,
        "Alexa": 99,
        "Vishnu": 99
        }

    return render_template("index.html", marks = marks)

app.run(debug = True)

