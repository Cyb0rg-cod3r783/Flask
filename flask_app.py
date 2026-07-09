from flask import Flask, render_template

app = Flask(__name__)

@app.route("/home")
def home():
    return render_template("home.html", name = "Tejas")

@app.route("/products")
def products():
    product_list = [
        {'name': 'Laptop', 'price': 999},
        {'name': 'Phone', 'price': 599},
        {'name': 'Tablet', 'price': 399}
    ]

    return render_template("product1.html", products = product_list)

if __name__ == "__main__":
    app.run(debug = True)