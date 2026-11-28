from flask import Flask, render_template, request
from planner import plan

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    path = None
    start = "A"
    goal = "H"

    if request.method == "POST":
        start = request.form["start"]
        goal = request.form["goal"]
        path = plan(start, goal)

    return render_template("index.html",
                           path=path, start=start, goal=goal)

if __name__ == "__main__":
    app.run(debug=True, port=5009)
    
