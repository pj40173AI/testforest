from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Welcome to this Flask best Course. This is an amazing cource"

@app.route("/index")
def index():
    return "Welcome to Index page"

if __name__ == "__main__":
    app.run(debug=True)
