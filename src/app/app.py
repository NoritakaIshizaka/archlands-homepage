from flask import Flask, render_template
from .content_loader import load_content

app = Flask(__name__)


@app.route("/")
def index():
    content = load_content()
    return render_template("index.html", **content)
