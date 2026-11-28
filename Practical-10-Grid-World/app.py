from flask import Flask, render_template
from gridworld import value_iteration

app = Flask(__name__)

@app.route("/")
def home():
    values = value_iteration()
    return render_template("index.html", values=values)

if __name__ == "__main__":
    app.run(debug=True, port=5010)
    
