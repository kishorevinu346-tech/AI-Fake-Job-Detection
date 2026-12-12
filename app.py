
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import joblib

app = Flask(__name__)
CORS(app)

# Load trained ML model
model = joblib.load("fake_job_model.pkl")

def create_database():
    conn = sqlite3.connect("fake_job.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS job_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            company TEXT,
            description TEXT,
            salary TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return "Fake Job Detection Backend Started!"


@app.route("/check-job", methods=["POST"])
def check_job():
    data = request.get_json()

    if not data:
        return jsonify({"message": "Please provide job details!"}), 400

    if not all(data.get(field) for field in
               ["title", "company", "description", "salary"]):
        return jsonify({"message": "All job details are required!"}), 400

    job_text = (
        data["title"] + " " +
        data["company"] + " " +
        data["description"] + " "
    )

    prediction = model.predict([job_text])[0]
    probabilities = model.predict_proba([job_text])[0]
    fake_index = list(model.classes_).index(1)
    risk_score = round(probabilities[fake_index] * 100, 2)

    if prediction == 1:
        status = "Fake"
        message = "Fake Job Posting Detected!"
        risk_level = "High"
    else:
        status = "Real"
        message = "Genuine Job Posting!"
        risk_level = "Low"

    conn = sqlite3.connect("fake_job.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO job_details
        (title, company, description, salary, status)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["title"],
        data["company"],
        data["description"],
        data["salary"],
        status
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "message": message,
        "status": status,
        "risk_level": risk_level,
        "risk_score": risk_score
    })


if __name__ == "__main__":
    create_database()
    app.run(debug=True)
