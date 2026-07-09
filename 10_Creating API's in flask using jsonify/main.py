from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def hello_world():
    marks = {
        "harry": 56,
        "tejas": 39,
        "soham": 85,
        "jiya": 90,
        "tanishka": 48,
        "madhura": 99,
        "arya": 65
    }

    values = [1, marks, 67]

    return jsonify(values)

app.run(debug = True)