#!/usr/bin/env python3

import os
import socket
from flask import Flask, request, jsonify
import mysql.connector


APP_VERSION = "2.1.1"

app = Flask(__name__)

# -----------------------------
# Database configuration
# -----------------------------

DB_HOST = os.environ.get("DB_HOST", "mysql-write")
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


# -----------------------------
# Root endpoint
# -----------------------------

@app.route("/messages")
def index():
    return jsonify({
        "service": "messaging-service",
        "version": APP_VERSION,
        "status": "running",
        "api_pod": socket.gethostname()
    })


# -----------------------------
# Liveness probe
# -----------------------------

@app.route("/live")
def live():
    return {"status": "alive"}, 200


# -----------------------------
# Readiness probe
# -----------------------------

@app.route("/ready")
def ready():
    try:
        conn = get_db_connection()
        conn.close()
        return {"status": "ready"}, 200
    except Exception:
        return {"status": "not ready"}, 503


# -----------------------------
# Health endpoint
# -----------------------------

@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        db_status = "healthy"
    except Exception:
        db_status = "unhealthy"

    return jsonify({
        "service": "messaging-service",
        "database": db_status
    })


# -----------------------------
# Send Message (WRITE)
# -----------------------------

@app.route("/messages", methods=["POST"])
def send_message():

    data = request.json

    required_fields = [
        "conversation_id",
        "sender_id",
        "receiver_id",
        "message"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO messages (conversation_id, sender_id, receiver_id, message)
            VALUES (%s, %s, %s, %s)
            """,
            (
                data["conversation_id"],
                data["sender_id"],
                data["receiver_id"],
                data["message"]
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
                "db_service": DB_HOST,
                "db_pod": db_host,
                "role": role
            },
            "operation": {
                "status": "message stored"
            }
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -----------------------------
# Get Conversation
# -----------------------------

@app.route("/messages/<conversation_id>")
def get_messages(conversation_id):

    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT sender_id, receiver_id, message, created_at
            FROM messages
            WHERE conversation_id = %s
            ORDER BY created_at
            """,
            (conversation_id,)
        )

        rows = cursor.fetchall()

        cursor.execute("SELECT @@hostname AS db_host")
        db_host = cursor.fetchone()["db_host"]

        # determine role
        role = "primary" if db_host == "mysql-0" else "replica"

        cursor.close()
        conn.close()

        return jsonify({
            "service_info": {
                "api_pod": socket.gethostname()
            },
            "database_info": {
                "db_service": DB_HOST,
                "db_pod": db_host,
                "role": role
            },
            "conversation": {
                "conversation_id": conversation_id,
                "messages": rows,
                "total": len(rows)
            }
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
