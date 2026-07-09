from flask import Flask, render_template

# app = Flask(__name__, static_url_path="/public") # this is how you change your static url path. So now, after doing this you should write http://127.0.0.1:5000/public/style.css to access the css file instead of http://127.0.0.1:5000/static/style.css

# CHANGING STATIC FOLDER LOCATION
# To change the location of where the static file comes from, we need to do something like this:-

# **app = Flask(__name__, static_folder="/assets")**

app = Flask(__name__, static_folder="static") # you can again change the static url path here.

@app.route("/")
def hello_world():
    return render_template("index.html") 

app.run(debug = True)