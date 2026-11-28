from flask import Flask, render_template, request
from bayesian import calculate

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    evidence = "yes"

    if request.method == "POST":
        evidence = request.form["wet"]
        result = calculate(evidence)

    return render_template("index.html", result=result, evidence=evidence)

if __name__ == "__main__":
    app.run(debug=True, port=5007)
    
