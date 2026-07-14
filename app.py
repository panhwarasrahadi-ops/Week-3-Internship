from flask import Flask, render_template
import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        name="Asra Hadi Panhwar",
        time=datetime.datetime.now()
    )

app.run(debug=True)