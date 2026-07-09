from flask import Flask, render_template

app = Flask(__name__)


@app.route("/products")
def product():
    products_list = [
    {'name': 'Laptop', 'price': 999},
    {'name': 'Phone', 'price': 599},
    {'name': 'Tablet', 'price': 399}
    ]
    
    return render_template("products1.html", products = products_list)
                            
if __name__ == '__main__':
    app.run(debug=True)
