from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        username = request.form["username"]

        url = f"https://api.github.com/users/{username}"
        response = requests.get(url)

        if response.status_code != 200:
            return render_template("index.html", error="User not found")

        data = response.json()
        return render_template("index.html", user=data)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
