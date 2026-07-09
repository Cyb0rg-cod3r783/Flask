# Flask leverages jinja 2 as its template engine.

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    marks = {
        "John" : 46,
        "Tejas": 95,
        "Alexa": 90,
        "Soham": 100
    }
    return render_template("index.html", marks = marks)

app.run(debug = True)