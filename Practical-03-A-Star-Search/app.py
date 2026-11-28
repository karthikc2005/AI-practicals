
from flask import Flask, render_template, request
from a_star import solve

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    path = None
    error = None
    choice = "manhattan"

    if request.method == "POST":
        try:
            start = tuple(map(int, request.form["puzzle"].split()))

            if len(start) != 9 or sorted(start) != list(range(9)):
                raise ValueError

            choice = request.form["heuristic"]
            path = solve(start, choice)

            if path is None:
                error = "No solution exists for this puzzle."

        except ValueError:
            error = "Enter numbers 0 to 8 exactly once, separated by spaces."

    return render_template("index.html", path=path, error=error, choice=choice)

if __name__ == "__main__":
    app.run(debug=True)
