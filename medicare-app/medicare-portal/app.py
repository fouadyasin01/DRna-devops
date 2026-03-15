#!/usr/bin/env python3
"""MediCare+ Patient Portal"""

import os
import socket
from flask import Flask, jsonify, request
import mysql.connector

APP_VERSION = "2.1.1"

app = Flask(__name__)

# ----------------------
# Database configuration
# ----------------------

DB_READ_HOST = os.environ.get("DB_READ_HOST", "mysql-read")
DB_WRITE_HOST = os.environ.get("DB_WRITE_HOST", "mysql-write")

DB_PORT = os.environ.get("DB_PORT", "3306")
DB_NAME = os.environ.get("MYSQL_DATABASE")
DB_USER = os.environ.get("MYSQL_USER")
DB_PASS = os.environ.get("MYSQL_PASSWORD")


# ----------------------
# DB connections
# ----------------------

def get_read_connection():
    return mysql.connector.connect(
        host=DB_READ_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        connection_timeout=5
    )


def get_write_connection():
    return mysql.connector.connect(
        host=DB_WRITE_HOST,
        port=int(DB_PORT),
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        connection_timeout=5
    )


# ----------------------
# Root endpoint
# ----------------------

@app.route("/")
def index():
    return jsonify({
        "service": "medicare-portal",
        "version": APP_VERSION,
        "status": "running",
        "api_pod": socket.gethostname()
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
        conn = get_read_connection()
        conn.close()
        return jsonify({"status": "ready"})
    except Exception:
        return jsonify({"status": "not ready"}), 503


# ----------------------
# Health Endpoint
# ----------------------

@app.route("/health")
def health():
    try:
        conn = get_read_connection()
        conn.close()
        db_status = "healthy"
    except Exception:
        db_status = "unhealthy"

    return jsonify({
        "service": "medicare-portal",
        "database": db_status
    })


# ----------------------
# Get Patients (READ)
# ----------------------

@app.route("/patients", methods=["GET"])
def patients():

    conn = get_read_connection()
    cursor = conn.cursor(dictionary=True)

    # identify DB pod
    cursor.execute("SELECT @@hostname AS db_host")
    db_host = cursor.fetchone()["db_host"]
    
    # determine role
    role = "primary" if db_host == "mysql-0" else "replica"

    cursor.execute("SELECT * FROM patients LIMIT 10")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify({
        "service_info": {
            "api_pod": socket.gethostname()
        },
        "database_info": {
            "db_service": DB_READ_HOST,
            "db_pod": db_host,
            "role": role
        },
        "patients": rows,
        "total": len(rows)
    })


# ----------------------
# Add Patient (WRITE)
# ----------------------

@app.route("/patients", methods=["POST"])
def add_patient():

    data = request.json

    required_fields = [
        "first_name",
        "last_name",
        "date_of_birth",
        "mrn",
        "status"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        conn = get_write_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO patients
            (first_name, last_name, date_of_birth, mrn, status)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                data["first_name"],
                data["last_name"],
                data["date_of_birth"],
                data["mrn"],
                data["status"]
            )
        )

        conn.commit()

        cursor.execute("SELECT @@hostname")
        db_host = cursor.fetchone()[0]

        # determine role
        role = "primary" if db_host == "mysql-0" else "replica"
        cursor.close()
        conn.close()

        return jsonify({
            "service_info": {
                "api_pod": socket.gethostname()
            },
            "database_info": {
                "db_service": DB_WRITE_HOST,
                "db_pod": db_host,
                "role": role
            },
            "operation": {
                "status": "patient added"
            }
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)