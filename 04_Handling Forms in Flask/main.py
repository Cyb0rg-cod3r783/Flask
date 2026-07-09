# get request is a request where you request something from the server and it gives you the webpage

# post request is a request where you have a get request with some payload

from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods = ["GET", "POST"]) # By default a route only accepts a get requests. For post request you have to put the method
def hello_world():
    if (request.method == "POST"):
        # Handle the form
        name = request.form.get("name")
        email = request.form.get("email")
        try:
            with open("file.txt", 'w') as file:
                file.write(f"The name is {name} and email is {email}")
        except Exception as e:
            print("Error writing to file:", e)
        return render_template("contact.html")
    else:
        return render_template("contact.html")

app.run(debug = True)