from flask import Flask

app = Flask("Expense Tracker")

@app.route("/")
def home():
    return "Hello world"


if __name__ == "__main__":
    app.run()