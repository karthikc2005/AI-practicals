from flask import Flask, render_template, request
from expert import diagnose

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        symptoms = request.form.getlist("symptoms")
        if symptoms:
            result = diagnose(symptoms)
        else:
            result = "Please select at least one symptom."

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
    
