#!/usr/bin/env python3
import os
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "db")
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
        password=DB_PASS
    )


@app.route("/health")
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({"status": "ok"})
    except:
        return jsonify({"status": "unhealthy"}), 500


# -----------------------------
# Send Message
# -----------------------------
@app.route("/messages", methods=["POST"])
def send_message():
    data = request.json

    conversation_id = data.get("conversation_id")
    sender_id = data.get("sender_id")
    receiver_id = data.get("receiver_id")
    message = data.get("message")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO messages (conversation_id, sender_id, receiver_id, message)
        VALUES (%s, %s, %s, %s)
        """,
        (conversation_id, sender_id, receiver_id, message)
    )

    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"status": "message stored"}), 201


# -----------------------------
# Get Conversation
# -----------------------------
@app.route("/messages/<conversation_id>")
def get_messages(conversation_id):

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

    cursor.close()
    conn.close()

    return jsonify({
        "conversation_id": conversation_id,
        "messages": rows,
        "total": len(rows)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)