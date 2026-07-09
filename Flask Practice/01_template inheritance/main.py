from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    product_list = {
        "Laptop" : 100000,
        "Mouse" : 500,
        "Keyboard" : 3000
    }
    return render_template("index.html", products = product_list)

app.run(debug = True)