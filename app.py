from flask import Flask, render_template
from main import load_expenses

app = Flask(__name__)

@app.route("/")
def home():
    expenses = load_expenses()
    return render_template("index.html", expenses=expenses)


if __name__ == "__main__":
    app.run(debug=True)