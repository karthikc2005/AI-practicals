from flask import Flask, render_template, request
from nqueens import solve

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    solutions = []
    n = 4

    if request.method == "POST":
        n = int(request.form["n"])
        if 1 <= n <= 10:
            solutions = solve(n)

    return render_template("index.html", solutions=solutions, n=n)

if __name__ == "__main__":
    app.run(debug=True, port=5006)
    
