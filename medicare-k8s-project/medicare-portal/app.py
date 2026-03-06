#!/usr/bin/env python3
"""MediCare+ Patient Portal"""

import os
from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "mysql-read")
DB_PORT = os.environ.get("DB_PORT", "3306")
DB_NAME = os.environ.get("MYSQL_DATABASE")
DB_USER = os.environ.get("MYSQL_USER")
DB_PASS = os.environ.get("MYSQL_PASSWORD")


def get_db_connection():
    return mysql.connector.connect(
        host=DB_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        connection_timeout=5
    )


# ----------------------
# Root
# ----------------------
@app.route("/")
def index():
    return jsonify({
        "service": "medicare-portal",
        "version": "3.0.0",
        "status": "running"
    })


# ----------------------
# Liveness Probe
# ----------------------
@app.route("/live")
def live():
    return jsonify({"status": "alive"})


# ----------------------
# Readiness Probe
# ----------------------
@app.route("/ready")
def ready():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "ready"})
    except:
        return jsonify({"status": "not ready"}), 503


# ----------------------
# Health Endpoint
# ----------------------
@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        db_status = "healthy"
    except:
        db_status = "unhealthy"

    return jsonify({
        "service": "medicare-portal",
        "database": db_status
    })


# ----------------------
# Patients Endpoint
# ----------------------
@app.route("/patients")
def patients():

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patients LIMIT 10")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify({
        "patients": rows,
        "total": len(rows)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)