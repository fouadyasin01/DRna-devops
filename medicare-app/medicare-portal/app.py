#!/usr/bin/env python3
"""MediCare+ Patient Portal"""

import os
import socket
from flask import Flask, jsonify, request
import mysql.connector

APP_VERSION = "2.3.0 NEW"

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

from flask import Response

@app.route("/")
def index():
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>MediCare+ Portal  V2</title>
        <style>
            body {{
                font-family: Arial;
                text-align: center;
                padding: 50px;
                background-color: {"#0f172a" if "NEW" in APP_VERSION else "#1e293b"};
                color: white;
            }}
            h1 {{
                font-size: 3em;
            }}
            .version {{
                font-size: 2em;
                margin-top: 20px;
                color: {"#22c55e" if "NEW" in APP_VERSION else "#38bdf8"};
            }}
        </style>
    </head>
    <body>
        <h1>🏥 MediCare+ Portal      "Portal 'Staging'  Environment Image"</h1>
        <div class="version">Version: {APP_VERSION}</div>
        <p>Pod: {socket.gethostname()}</p>
    </body>
    </html>
    """
    return Response(html, mimetype='text/html')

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

    cursor.execute("SELECT @@hostname AS db_host")
    db_host = cursor.fetchone()["db_host"]

    role = "primary" if db_host == "mysql-0" else "replica"

    cursor.execute("SELECT * FROM patients LIMIT 10")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    table_rows = ""
    for p in rows:
        table_rows += f"""
        <tr>
            <td>{p.get('id', '')}</td>
            <td>{p.get('first_name', '')}</td>
            <td>{p.get('last_name', '')}</td>
            <td>{p.get('date_of_birth', '')}</td>
            <td>{p.get('mrn', '')}</td>
            <td>{p.get('status', '')}</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Patients - MediCare+</title>
        <style>
            body {{
                font-family: Arial;
                background-color: #0f172a;
                color: white;
                text-align: center;
                padding: 30px;
            }}
            h1 {{
                margin-bottom: 10px;
            }}
            table {{
                margin: auto;
                border-collapse: collapse;
                width: 90%;
                background: #1e293b;
                border-radius: 10px;
                overflow: hidden;
            }}
            th, td {{
                padding: 12px;
                border-bottom: 1px solid #334155;
            }}
            th {{
                background-color: #38bdf8;
                color: black;
            }}
            tr:hover {{
                background-color: #334155;
            }}
            .info {{
                margin-bottom: 20px;
                font-size: 14px;
                color: #94a3b8;
            }}
        </style>
    </head>
    <body>

        <h1>👨‍⚕️ Patient Records   V2</h1>

        <div class="info">
            Version: {APP_VERSION} | API Pod: {socket.gethostname()} | DB: {db_host} ({role})
        </div>

        <table>
            <tr>
                <th>ID</th>
                <th>First Name</th>
                <th>Last Name</th>
                <th>DOB</th>
                <th>MRN</th>
                <th>Status</th>
            </tr>
            {table_rows}
        </table>

    </body>
    </html>
    """

    return Response(html, mimetype="text/html")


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