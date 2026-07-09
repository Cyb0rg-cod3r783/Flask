from flask import Flask, render_template

app = Flask(__name__)

@app.route("/user/<name>")
def user_profile(name):
    user_data = {
        "name" : name,
        'age' : 25,
        'hobbies': ['reading', 'coding', 'gaming']

    }

    return render_template('profile.html', user = user_data)

if __name__ == '__main__':
    app.run(debug = True)

#     <!-- Key Jinja2 Features:

# {{ variable }} - Display a variable
# {% for item in list %} - Loop through lists
# {% if condition %} - Conditional statements
# {{ dict.key }} - Access dictionary values -->