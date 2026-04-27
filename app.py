from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Git Q2 Running"

app.run(debug=True)