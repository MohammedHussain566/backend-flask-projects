from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Poll Data
poll_data = {
    "Python": 0,
    "JavaScript": 0,
    "Java": 0,
    "C++": 0
}


# Home Route
@app.route("/")
def home():
    return render_template(
        "index.html",
        poll_data=poll_data
    )


# Vote Route
@app.route("/vote", methods=["POST"])
def vote():

    selected_option = request.form.get("language")

    if selected_option in poll_data:
        poll_data[selected_option] += 1

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)