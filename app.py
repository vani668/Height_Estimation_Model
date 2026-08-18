from flask import Flask, render_template, request
import pandas as pd
import sqlite3
import os

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score

app = Flask(__name__)

# ==========================
# DATABASE SETUP
# ==========================

def init_db():
    conn = sqlite3.connect('predictions.db')
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS prediction_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            age INTEGER,
            gender TEXT,
            weight REAL,
            predicted_height REAL
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ==========================
# LOAD DATASET
# ==========================

data = pd.read_csv("height_data.csv")

X = data[['Age', 'Gender', 'Weight']]
y = data['Height']

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
accuracy = round(r2_score(y_test, y_pred) * 100, 2)

# ==========================
# HOME PAGE
# ==========================

@app.route('/')
def home():
    return render_template(
        'index.html',
        accuracy=accuracy
    )

# ==========================
# PREDICTION
# ==========================

@app.route('/predict', methods=['POST'])
def predict():

    age = int(request.form['age'])
    gender_text = request.form['gender']
    weight = float(request.form['weight'])

    gender = 0 if gender_text == "Male" else 1

    prediction = model.predict(
        [[age, gender, weight]]
    )[0]

    prediction = round(prediction, 2)

    conn = sqlite3.connect('predictions.db')
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO prediction_history
        (age, gender, weight, predicted_height)
        VALUES (?, ?, ?, ?)
    """, (
        age,
        gender_text,
        weight,
        prediction
    ))

    conn.commit()
    conn.close()

    return render_template(
        'result.html',
        age=age,
        gender=gender_text,
        weight=weight,
        prediction=prediction,
        accuracy=accuracy
    )

# ==========================
# HISTORY PAGE
# ==========================

@app.route('/history')
def history():

    conn = sqlite3.connect('predictions.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM prediction_history
        ORDER BY id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return render_template(
        'history.html',
        records=rows
    )

# ==========================
# ABOUT PAGE
# ==========================

@app.route('/about')
def about():
    return """
    <h2>Height Estimation Model</h2>
    <p>Developed using Flask and Linear Regression.</p>
    <p>Inputs: Age, Gender, Weight</p>
    <p>Output: Predicted Height</p>
    """

# ==========================
# MAIN
# ==========================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )