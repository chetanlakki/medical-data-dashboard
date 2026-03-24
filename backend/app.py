from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3
app = Flask(__name__)
CORS(app)
def get_db_connection():
    conn=sqlite3.connect("hospital.db")
    conn.row_factory=sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        gender TEXT,
        disease TEXT
    )
    """)

    conn.commit()
    conn.close()   

  

@app.route("/")
def home():
    return "Backend is running"
@app.route("/patients")
def get_patients():
    print("PATIENTS API CALLED")
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()

    patients = []

    for row in rows:
        patients.append({
            "id": row["id"],
            "name": row["name"],
            "age": row["age"],
            "gender": row["gender"],
            "disease": row["disease"]
        })

    conn.close()
    return jsonify(patients)
def insert_sample_data():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM patients")

    data = [
        ("chetan", 21, "Male", "Fever"),
        ("samantha", 30, "Female", "Diabetes"),
        ("srinivas", 40, "Male", "High BP")
    ]

    cursor.executemany(
        "INSERT INTO patients (name, age, gender, disease) VALUES (?, ?, ?, ?)",
        data
    )

    conn.commit()
    conn.close()
@app.route("/add",methods=["POST"])
def add_patient():
    data=request.get_json()
    name=data["name"]
    age=data["age"]
    gender=data["gender"]
    disease=data["disease"]
    conn=get_db_connection()
    cursor=conn.cursor()
    cursor.execute(
        "INSERT INTO patients (name, age, gender, disease) VALUES (?, ?, ?, ?)",
        (name, age, gender, disease)
    )
    conn.commit()
    conn.close()
    return jsonify({"message":"Patient added successfully"})
@app.route("/filter")
def filter_patients():
    disease = request.args.get("disease")

    conn = get_db_connection()
    cursor = conn.cursor()

    if disease:
        cursor.execute(
            "SELECT * FROM patients WHERE disease = ?",
            (disease,)
        )
    else:
        cursor.execute("SELECT * FROM patients")

    rows = cursor.fetchall()

    patients = []
    for row in rows:
        patients.append({
            "id": row["id"],
            "name": row["name"],
            "age": row["age"],
            "gender": row["gender"],
            "disease": row["disease"]
        })

    conn.close()
    return jsonify(patients)
@app.route("/delete/<int:id>", methods=["DELETE"])
def delete_patient(id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM patients WHERE id = ?", (id,))
    
    conn.commit()
    conn.close()

    return jsonify({"message": "Patient deleted"})
if __name__ == "__main__":
    create_table()
    app.run(debug=True)
