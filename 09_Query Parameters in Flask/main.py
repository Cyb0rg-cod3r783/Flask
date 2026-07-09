# request.args is used to get the qeury parameters
# never use confidential information in query parameter.
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def hello_world():
    name = "Tejas"
    token = 67000
    if "name" in request.args.keys():
        name = request.args['name']
    if "token" in request.args.keys():
        token = request.args['token']
    return render_template("index.html", name = name, token = token)

app.run(debug = True)