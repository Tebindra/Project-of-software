"""
Library Management System — Flask Backend
==========================================
Handles user authentication with MySQL + bcrypt password hashing.
"""

import os
import logging
from datetime import datetime

from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error
import bcrypt
from dotenv import load_dotenv

# ── Load environment variables ─────────────────────────────────────
load_dotenv()

# ── App setup ─────────────────────────────────────────────────────
app = Flask(__name__)
CORS(app)  # Allow all origins; restrict in production

# ── Logging setup ─────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("library.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# ══════════════════════════════════════════════════════════════════
#  DATABASE HELPERS
# ══════════════════════════════════════════════════════════════════

def get_db_connection():
    """Return a new MySQL connection using env variables."""
    try:
        conn = mysql.connector.connect(
            host     = os.getenv("DB_HOST",     "localhost"),
            port     = int(os.getenv("DB_PORT", "3306")),
            user     = os.getenv("DB_USER",     "root"),
            password = os.getenv("DB_PASSWORD", ""),
            database = os.getenv("DB_NAME",     "library_db"),
            autocommit=True
        )
        return conn
    except Error as e:
        logger.error("Database connection failed: %s", e)
        return None


def init_db():
    """
    Create 'library_db' and 'users' table if they don't exist.
    Also inserts a demo user so the login works out of the box.
    """
    try:
        # Connect without specifying a database first
        conn = mysql.connector.connect(
            host     = os.getenv("DB_HOST",     "localhost"),
            port     = int(os.getenv("DB_PORT", "3306")),
            user     = os.getenv("DB_USER",     "root"),
            password = os.getenv("DB_PASSWORD", ""),
        )
        cursor = conn.cursor()

        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS library_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
        cursor.execute("USE library_db;")

        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id         INT          AUTO_INCREMENT PRIMARY KEY,
                email      VARCHAR(255) NOT NULL UNIQUE,
                password   VARCHAR(255) NOT NULL,
                full_name  VARCHAR(150),
                role       ENUM('member','librarian','admin') DEFAULT 'member',
                created_at DATETIME     DEFAULT CURRENT_TIMESTAMP,
                last_login DATETIME
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
        """)

        # Insert a demo user if the table is empty
        cursor.execute("SELECT COUNT(*) FROM users;")
        count = cursor.fetchone()[0]
        if count == 0:
            demo_pw = bcrypt.hashpw(b"Demo@1234", bcrypt.gensalt()).decode("utf-8")
            cursor.execute(
                "INSERT INTO users (email, password, full_name, role) VALUES (%s, %s, %s, %s)",
                ("demo@library.com", demo_pw, "Demo Librarian", "librarian")
            )
            logger.info("Demo user created  →  email: demo@library.com  |  password: Demo@1234")

        conn.commit()
        cursor.close()
        conn.close()
        logger.info("Database initialised successfully.")
    except Error as e:
        logger.error("init_db failed: %s", e)


# ══════════════════════════════════════════════════════════════════
#  ROUTES
# ══════════════════════════════════════════════════════════════════

@app.route("/", methods=["GET"])
def health_check():
    """Simple health-check endpoint."""
    return jsonify({
        "status":  "ok",
        "service": "Library Management System API",
        "version": "1.0.0",
        "time":    datetime.utcnow().isoformat() + "Z"
    }), 200


# ── POST /login ────────────────────────────────────────────────────
@app.route("/login", methods=["POST"])
def login():
    """
    Authenticate a user.

    Request body (JSON):
        { "email": "...", "password": "..." }

    Returns:
        200 — success with user info
        400 — missing / invalid fields
        401 — wrong credentials
        500 — server / DB error
    """
    data = request.get_json(silent=True)

    # ── 1. Parse & validate input ──────────────────────────────
    if not data:
        logger.warning("Login attempt with no JSON body.")
        return jsonify({"status": "error", "message": "Request body must be JSON."}), 400

    email    = (data.get("email")    or "").strip().lower()
    password = (data.get("password") or "").strip()

    if not email:
        return jsonify({"status": "error", "message": "Email is required."}), 400
    if not password:
        return jsonify({"status": "error", "message": "Password is required."}), 400
    if "@" not in email:
        return jsonify({"status": "error", "message": "Enter a valid email address."}), 400

    # ── 2. Fetch user from DB ──────────────────────────────────
    conn = get_db_connection()
    if conn is None:
        return jsonify({"status": "error", "message": "Database unavailable. Please try later."}), 500

    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "SELECT id, email, password, full_name, role FROM users WHERE email = %s LIMIT 1",
            (email,)
        )
        user = cursor.fetchone()

        # ── 3. Verify password ─────────────────────────────────
        if not user or not bcrypt.checkpw(password.encode("utf-8"), user["password"].encode("utf-8")):
            logger.warning("Failed login attempt for email: %s", email)
            return jsonify({"status": "error", "message": "Invalid email or password."}), 401

        # ── 4. Update last_login timestamp ─────────────────────
        cursor.execute(
            "UPDATE users SET last_login = %s WHERE id = %s",
            (datetime.utcnow(), user["id"])
        )
        conn.commit()

        logger.info("Successful login — user_id=%s  email=%s", user["id"], email)

        return jsonify({
            "status":  "success",
            "message": "Login successful",
            "user": {
                "id":        user["id"],
                "email":     user["email"],
                "full_name": user["full_name"],
                "role":      user["role"]
            }
        }), 200

    except Error as e:
        logger.error("DB error during login: %s", e)
        return jsonify({"status": "error", "message": "Internal server error."}), 500
    finally:
        cursor.close()
        conn.close()


# ── POST /register  (bonus endpoint) ──────────────────────────────
@app.route("/register", methods=["POST"])
def register():
    """
    Register a new library member.

    Request body (JSON):
        { "email": "...", "password": "...", "full_name": "..." }
    """
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"status": "error", "message": "Request body must be JSON."}), 400

    email     = (data.get("email")     or "").strip().lower()
    password  = (data.get("password")  or "").strip()
    full_name = (data.get("full_name") or "").strip()

    if not email or not password:
        return jsonify({"status": "error", "message": "Email and password are required."}), 400
    if len(password) < 6:
        return jsonify({"status": "error", "message": "Password must be at least 6 characters."}), 400

    hashed_pw = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

    conn = get_db_connection()
    if conn is None:
        return jsonify({"status": "error", "message": "Database unavailable."}), 500

    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (email, password, full_name) VALUES (%s, %s, %s)",
            (email, hashed_pw, full_name)
        )
        conn.commit()
        logger.info("New user registered: %s", email)
        return jsonify({"status": "success", "message": "Registration successful. You may now sign in."}), 201
    except mysql.connector.IntegrityError:
        return jsonify({"status": "error", "message": "An account with that email already exists."}), 409
    except Error as e:
        logger.error("DB error during register: %s", e)
        return jsonify({"status": "error", "message": "Internal server error."}), 500
    finally:
        cursor.close()
        conn.close()


# ══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    init_db()
    app.run(
        host  = os.getenv("FLASK_HOST", "0.0.0.0"),
        port  = int(os.getenv("FLASK_PORT", "5000")),
        debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )