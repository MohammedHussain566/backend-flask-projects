from flask import Flask, render_template, request, redirect
import random
import string

app = Flask(__name__)

# URL Storage
url_mapping = {}


# Generate Short Code
def generate_short_code(length=5):

    characters = string.ascii_letters + string.digits

    short_code = ''.join(
        random.choice(characters)
        for _ in range(length)
    )

    return short_code


# Home Route
@app.route("/")
def home():

    return render_template(
        "index.html",
        url_mapping=url_mapping
    )


# Shorten URL
@app.route("/shorten", methods=["POST"])
def shorten_url():

    original_url = request.form["original_url"]

    short_code = generate_short_code()

    url_mapping[short_code] = original_url

    short_url = request.host_url + short_code

    return render_template(
        "index.html",
        short_url=short_url,
        url_mapping=url_mapping
    )


# Redirect Route
@app.route("/<short_code>")
def redirect_url(short_code):

    if short_code in url_mapping:
        return redirect(url_mapping[short_code])

    return "URL Not Found"


if __name__ == "__main__":
    app.run(debug=True)