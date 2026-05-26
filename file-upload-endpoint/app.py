from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# Home Route
@app.route("/")
def home():
    return render_template("index.html")


# Upload Route
@app.route("/upload", methods=["POST"])
def upload_file():

    if "file" not in request.files:
        return "No file uploaded"

    file = request.files["file"]

    if file.filename == "":
        return "Please select a file"

    if file and file.filename.endswith(".txt"):

        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        # Read file content
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        # Count words
        word_count = len(content.split())

        return render_template(
            "index.html",
            word_count=word_count,
            filename=file.filename
        )

    return "Only .txt files are allowed"


if __name__ == "__main__":
    app.run(debug=True)