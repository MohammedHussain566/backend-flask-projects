from flask import Flask, render_template, request
import requests

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/convert", methods=["POST"])
def convert_currency():

    amount = float(request.form["amount"])
    from_currency = request.form["from_currency"].upper()
    to_currency = request.form["to_currency"].upper()

    url = f"https://api.exchangerate-api.com/v4/latest/{from_currency}"

    response = requests.get(url)
    data = response.json()

    if "rates" in data and to_currency in data["rates"]:

        rate = data["rates"][to_currency]

        converted_amount = amount * rate

        return render_template(
            "index.html",
            result=round(converted_amount, 2),
            amount=amount,
            from_currency=from_currency,
            to_currency=to_currency
        )

    return render_template(
        "index.html",
        error="Invalid Currency Code"
    )


if __name__ == "__main__":
    app.run(debug=True)