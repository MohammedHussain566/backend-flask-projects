from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Book Storage
books = []


# Home Route
@app.route("/")
def home():
    return render_template(
        "index.html",
        books=books
    )


# Add Book
@app.route("/add", methods=["POST"])
def add_book():

    title = request.form["title"]
    author = request.form["author"]
    year = request.form["year"]

    books.append({
        "title": title,
        "author": author,
        "year": year
    })

    return redirect("/")


# Delete Book
@app.route("/delete/<int:index>")
def delete_book(index):

    if 0 <= index < len(books):
        books.pop(index)

    return redirect("/")


# Edit Book
@app.route("/edit/<int:index>", methods=["POST"])
def edit_book(index):

    if 0 <= index < len(books):

        books[index]["title"] = request.form["title"]

        books[index]["author"] = request.form["author"]

        books[index]["year"] = request.form["year"]

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)