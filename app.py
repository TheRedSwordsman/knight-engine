from flask import Flask, send_from_directory

# Serve files from the same folder as app.py
app = Flask(__name__, static_folder=".", static_url_path="")


@app.route("/")
def index():
    return send_from_directory(".", "index.html")


if __name__ == "__main__":
    app.run(port=5001, debug=True)