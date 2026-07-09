# Only add the files you want to keep public in static. Do not add confidential files to the static folder



# from flask import Flask, render_template

# app = Flask(__name__) # Flask is the flask class which is imported from the flask, which is used to create the flask app 

# @app.route("/") # This is a decorator which tell that whenever somebody goes to '/' run the following function and return the given value.
# def hello_world():
#     return render_template("index.html")

# app.run(debug = True)


from flask import Flask

app = Flask(__name__) # One Flask app instance: Use the same app for all routes

@app.route("/")
def greeting():
    return "Welcome to my Flask app"

# print(f"The value of __name__ is: {__name__}")

# if __name__ == '__main__':
#     print("This file is being run directly!")
# else:
#     print("This file is being imported!")

@app.route("/about")
def about_page():
    return "This is the about page "

@app.route("/contact")
def contact_page():
    return "This is the contact page"

@app.route("/user/<name>")
def user_name(name):
    return f"Hello, {name}!"

@app.route("/square/<int:number>")
def square_number(number):
    return f"The square of {number} is {number**2}"

if __name__ == "__main__":
    app.run(debug = True)

# You can also use localhost:5000 instead of 127.0.0.1:5000 - they're the same thing!
