from flask import Flask, redirect, render_template, request, url_for

web = Flask(__name__)


@web.route("/")
def home():
    return render_template("home.html")


@web.route("/register")
def register():
    return render_template("register.html")


@web.route("/confirmation", methods=["GET", "POST"])
def confirmation():
    if request.method == "POST":
        username = request.form.get("username", "")
        city = request.form.get("city", "")
        number = request.form.get("number", "")
        email = request.form.get("email", "")
        return render_template(
            "confirm.html",
            username=username,
            city=city,
            number=number,
            email=email,
            user_image=url_for("static", filename="istockphoto-1473666403-612x612.jpg"),
        )
    return redirect(url_for("register"))


if __name__ == "__main__":
    web.run(debug=True)
