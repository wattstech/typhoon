from flask import Flask, render_template
import inventory

app = Flask(__name__)



@app.route("/")
def index():
    my_inventory = inventory.inventory_fetch()
    return render_template("index.html", my_inventory=my_inventory)

@app.route("/inventory")
def inventory_list():
    my_inventory = inventory.inventory_row_fetch()
    return render_template("inventory.html", my_inventory=my_inventory)

@app.route("/administration")
def administration():
    return render_template("administration.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

@app.route("/display")
def display():
    my_inventory = inventory.inventory_fetch()
    return render_template("display.html", my_inventory=my_inventory)

if __name__ == "__main__":
    app.run(debug=True)