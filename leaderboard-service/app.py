from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Leaderboard Data
players = []


# Home Route
@app.route("/")
def home():

    sorted_players = sorted(
        players,
        key=lambda x: x["score"],
        reverse=True
    )

    return render_template(
        "index.html",
        players=sorted_players
    )


# Add Player
@app.route("/add", methods=["POST"])
def add_player():

    name = request.form["name"]
    score = int(request.form["score"])

    players.append({
        "name": name,
        "score": score
    })

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)