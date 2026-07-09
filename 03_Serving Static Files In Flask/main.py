from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html")

app.run(port = 8000, debug = True)

# If we write http://127.0.0.1:8000/static/1.zip in the search bar. The zip 1 file will be downloaded