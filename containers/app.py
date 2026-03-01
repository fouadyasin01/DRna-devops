
#!/usr/bin/env python3
"""MediCare+ Patient Portal - Flask Application"""

import os
import time
from flask import Flask, jsonify
from dotenv import load_dotenv

# Load variables from .env (for local development)
load_dotenv()

app = Flask(__name__)

# Database configuration (aligned with MySQL environment variables)
DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = os.environ.get("DB_PORT", "3306")

DB_NAME = os.environ.get("MYSQL_DATABASE")
DB_USER = os.environ.get("MYSQL_USER")
DB_PASS = os.environ.get("MYSQL_PASSWORD")


def get_db_connection():
    """Attempt to connect to MySQL database"""
    try:
        import mysql.connector
        conn = mysql.connector.connect(
            host=DB_HOST,
            port=int(DB_PORT),
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            connection_timeout=5
        )
        return conn
    except Exception as e:
        return None

@app.route("/")
def index():
    return jsonify({
        "service": "MediCare+ Patient Portal",
        "version": "3.0.0",
        "status": "running"
    })

@app.route("/health")
def health():
    db_status = "healthy" if get_db_connection() else "unhealthy"
    return jsonify({
        "status": "ok" if db_status == "healthy" else "degraded",
        "database": db_status,
        "service": "medicare-portal"
    })

@app.route("/patients")
def patients():
    conn = get_db_connection()
    if not conn:
        return jsonify({"error": "Database unavailable"}), 503

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM patients LIMIT 10")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify({"patients": rows, "total": len(rows)})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
