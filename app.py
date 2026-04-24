from flask import Flask, render_template
from repository import BillRepository

app = Flask(__name__)
repo = BillRepository()

@app.route("/")
def index():
    bills = repo.get_featured_bills(15)
    return render_template("index.html", bills=bills)

if __name__ == "__main__":
    app.run(port=5000)