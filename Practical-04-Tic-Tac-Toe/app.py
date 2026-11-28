from flask import Flask, render_template, request
from minimax import minimax, winner

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    board = [" "] * 9
    result = ""

    if request.method == "POST":
        board = request.form.getlist("board")

        if len(board) != 9:
            board = [" "] * 9

        move = request.form.get("move")

        if move is not None and board[int(move)] == " ":
            board[int(move)] = "X"

            if not winner(board) and " " in board:
                best_score = -100
                best_move = None

                for i in range(9):
                    if board[i] == " ":
                        board[i] = "O"
                        score = minimax(board, False)
                        board[i] = " "

                        if score > best_score:
                            best_score = score
                            best_move = i

                if best_move is not None:
                    board[best_move] = "O"

        w = winner(board)

        if w == "X":
            result = "You Win!"
        elif w == "O":
            result = "Computer Wins!"
        elif " " not in board:
            result = "It's a Draw!"

    return render_template("index.html", board=board, result=result)

if __name__ == "__main__":
    app.run(debug=True)
    
