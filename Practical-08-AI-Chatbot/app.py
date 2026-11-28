from flask import Flask, render_template, request
from chatbot import chatbot_response

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    user_message = ""
    response = ""

    if request.method == "POST":
        user_message = request.form["message"]
        response = chatbot_response(user_message)

    return render_template("index.html",
                           user_message=user_message,
                           response=response)

if __name__ == "__main__":
    app.run(debug=True, port=5008)
    
