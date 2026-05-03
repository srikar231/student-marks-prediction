from flask import Flask, render_template, request
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

X = np.array([
    [2, 7, 80],
    [4, 6, 70],
    [6, 8, 90],
    [8, 7, 95],
    [3, 6, 60],
    [5, 8, 85],
    [7, 7, 88],
    [9, 8, 98]
])

y = np.array([30, 45, 70, 80, 35, 60, 75, 90])

model = LinearRegression()
model.fit(X, y)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        hours = float(request.form["hours"])
        sleep = float(request.form["sleep"])
        attendance = float(request.form["attendance"])

        prediction = model.predict([[hours, sleep, attendance]])

        result = round(prediction[0], 2)

    return render_template("index.html", result=result)

app.run(debug=True)