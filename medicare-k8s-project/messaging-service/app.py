#!/usr/bin/env pytho3

import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

DB_HOST = os.environ.get("DB_HOST", "localhost")
DB_PORT = os.environ.get("DB_PORT", "3306")

DB_NAME = os.environ.get("MYSQL_DATABASE")
DB_USER = os.environ.get("MYSQL_USER")
DB_PASS = os.environ.get("MYSQL_PASSWORD")


def get_db_connection():
    try:
        import mysql.connector
        conn = mysql.connector.connect(
            host=DB_HOST,
            port=int(DB_PORT),
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        return conn
    except Exception:
        return None


@app.route("/health")
def health():
    return {"service": "messaging", "status": "ok"}


@app.route("/messages", methods=["POST"])
def send_message():

    data = request.json

    conn = get_db_connection()

    if not conn:
        return {"error": "database unavailable"}, 503

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO messages(sender_id, receiver_id, message) VALUES (%s,%s,%s)",
        (data["sender_id"], data["receiver_id"], data["message"])
    )

    conn.commit()

    cursor.close()
    conn.close()

    return {"status": "message stored"}


@app.route("/messages/<user_id>")
def get_messages(user_id):

    conn = get_db_connection()

    if not conn:
        return {"error": "database unavailable"}, 503

    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM messages WHERE receiver_id=%s",
        (user_id,)
    )

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return {"messages": rows, "total": len(rows)}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
