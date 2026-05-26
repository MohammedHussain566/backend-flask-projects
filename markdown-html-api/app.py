from flask import Flask, render_template, request
import markdown

app = Flask(__name__)


# Home Route
@app.route("/")
def home():
    return render_template("index.html")


# Convert Route
@app.route("/convert", methods=["POST"])
def convert_markdown():

    markdown_text = request.form["markdown_text"]

    html_output = markdown.markdown(markdown_text)

    return render_template(
        "index.html",
        markdown_text=markdown_text,
        html_output=html_output
    )


if __name__ == "__main__":
    app.run(debug=True)