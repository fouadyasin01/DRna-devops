#!/usr/bin/env python3
"""
MediCare+ Patient Portal

Features:
- Beautiful HTML UI
- Read / Write MySQL split
- Kubernetes health probes
- Prometheus /metrics endpoint
- HTTP metrics
- Business metrics
- Database metrics
- Portfolio-grade observability
"""

import os
import socket
import time
import mysql.connector

from flask import Flask, jsonify, request, Response
from prometheus_flask_exporter import PrometheusMetrics
from prometheus_client import Counter, Gauge

# ==================================================
# App Identity
# ==================================================

APP_NAME = "medicare-portal"
APP_VERSION = "3.1.0 PREMIUM"

app = Flask(__name__)

# ==================================================
# Prometheus Auto Metrics
# ==================================================

# Automatically adds:
# /metrics
# request count
# request latency
# status codes
# in-progress requests
metrics = PrometheusMetrics(app)

# ==================================================
# Custom Metrics
# ==================================================

# Business KPI:
# successful patient registrations
patients_created = Counter(
    "patients_created_total",
    "Total patients successfully created"
)

# Business KPI:
# patient records page views
patient_records_viewed = Counter(
    "patient_records_viewed_total",
    "Total patient records page views"
)

# DB connection failures
db_connection_failures = Counter(
    "db_connection_failures_total",
    "Total database connection failures"
)

# DB query count
# labels: read / write
db_queries = Counter(
    "db_queries_total",
    "Total database queries",
    ["type"]
)

# Read traffic by DB role
# labels: primary / replica
db_reads = Counter(
    "db_reads_total",
    "Database read operations by role",
    ["role"]
)

# App metadata
app_info = Gauge(
    "medicare_app_info",
    "Application metadata",
    ["service", "version", "pod"]
)

# ==================================================
# Environment Variables
# ==================================================

DB_READ_HOST = os.environ.get("DB_READ_HOST", "mysql-read")
DB_WRITE_HOST = os.environ.get("DB_WRITE_HOST", "mysql-write")

DB_PORT = int(os.environ.get("DB_PORT", "3306"))
DB_NAME = os.environ.get("MYSQL_DATABASE", "medicare")
DB_USER = os.environ.get("MYSQL_USER", "medicare")
DB_PASS = os.environ.get("MYSQL_PASSWORD", "password")

# ==================================================
# Static Labels
# ==================================================

app_info.labels(
    service=APP_NAME,
    version=APP_VERSION,
    pod=socket.gethostname()
).set(1)

# ==================================================
# DB Helpers
# ==================================================

def get_read_connection():
    try:
        return mysql.connector.connect(
            host=DB_READ_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            connection_timeout=5
        )
    except Exception:
        db_connection_failures.inc()
        raise


def get_write_connection():
    try:
        return mysql.connector.connect(
            host=DB_WRITE_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            connection_timeout=5
        )
    except Exception:
        db_connection_failures.inc()
        raise

# ==================================================
# Home
# ==================================================

@app.route("/")
def index():
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>MediCare+ Portal</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 50px;
                background: #0f172a;
                color: white;
            }}
            .card {{
                max-width: 760px;
                margin: auto;
                background: #1e293b;
                border-radius: 18px;
                padding: 35px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.35);
            }}
            h1 {{
                font-size: 3em;
                margin-bottom: 10px;
            }}
            .version {{
                color: #22c55e;
                font-size: 1.4em;
                margin-bottom: 10px;
            }}
            .meta {{
                color: #94a3b8;
                margin-top: 8px;
            }}
            a {{
                display: inline-block;
                margin-top: 20px;
                padding: 12px 20px;
                background: #38bdf8;
                color: black;
                text-decoration: none;
                border-radius: 10px;
                font-weight: bold;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🏥 MediCare+ Portal</h1>
            <p>This change is used to validate the end-to-end GitOps promotion workflow.</p>
            <div class="version">Version: {APP_VERSION}</div>
            <div class="meta">Pod: {socket.gethostname()}</div>
            <div class="meta">Demo Workflow Promotion</div>
            <a href="/patients">View Patient Records</a>
        </div>
    </body>
    </html>
    """
    return Response(html, mimetype="text/html")

# ==================================================
# Probes
# ==================================================

@app.route("/live")
def live():
    return jsonify({"status": "alive"}), 200


@app.route("/ready")
def ready():
    try:
        conn = get_read_connection()
        conn.close()
        return jsonify({"status": "ready"}), 200
    except Exception:
        return jsonify({"status": "not ready"}), 503


@app.route("/health")
def health():
    try:
        conn = get_read_connection()
        conn.close()
        db_status = "healthy"
    except Exception:
        db_status = "unhealthy"

    return jsonify({
        "service": APP_NAME,
        "version": APP_VERSION,
        "database": db_status,
        "pod": socket.gethostname()
    })

# ==================================================
# GET Patients
# ==================================================

@app.route("/patients", methods=["GET"])
def patients():

    start = time.time()

    patient_records_viewed.inc()
    db_queries.labels(type="read").inc()

    conn = get_read_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT @@hostname AS db_host")
    db_host = cursor.fetchone()["db_host"]

    role = "primary" if db_host == "mysql-0" else "replica"
    db_reads.labels(role=role).inc()

    cursor.execute("SELECT * FROM patients LIMIT 10")
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    duration_ms = round((time.time() - start) * 1000, 2)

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
        <title>Patient Records</title>
        <style>
            body {{
                font-family: Arial;
                background: #0f172a;
                color: white;
                text-align: center;
                padding: 30px;
            }}
            h1 {{
                margin-bottom: 10px;
            }}
            .meta {{
                color: #94a3b8;
                margin-bottom: 20px;
            }}
            table {{
                margin: auto;
                width: 92%;
                border-collapse: collapse;
                background: #1e293b;
                border-radius: 12px;
                overflow: hidden;
            }}
            th, td {{
                padding: 12px;
                border-bottom: 1px solid #334155;
            }}
            th {{
                background: #38bdf8;
                color: black;
            }}
            tr:hover {{
                background: #334155;
            }}
        </style>
    </head>
    <body>

        <h1>👨‍⚕️ Patient Records</h1>

        <div class="meta">
            Version: {APP_VERSION} |
            API Pod: {socket.gethostname()} |
            DB Pod: {db_host} ({role}) |
            Response Time: {duration_ms} ms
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

# ==================================================
# POST Patients
# ==================================================

@app.route("/patients", methods=["POST"])
def add_patient():

    data = request.get_json()

    required_fields = [
        "first_name",
        "last_name",
        "date_of_birth",
        "mrn",
        "status"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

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

        db_queries.labels(type="write").inc()
        patients_created.inc()

        cursor.execute("SELECT @@hostname")
        db_host = cursor.fetchone()[0]

        role = "primary" if db_host == "mysql-0" else "replica"

        cursor.close()
        conn.close()

        return jsonify({
            "service_info": {
                "service": APP_NAME,
                "version": APP_VERSION,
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

    except Exception as exc:
        return jsonify({"error": str(exc)}), 500

# ==================================================
# Main
# ==================================================

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)