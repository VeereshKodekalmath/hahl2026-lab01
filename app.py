from flask import Flask, jsonify
import signal
import sys
import os
import psycopg2

app = Flask(__name__)

# Read DB connection info from environment variables.
# These will be set when we run the container.
DB_HOST = os.environ.get("DB_HOST", "db")
DB_PORT = os.environ.get("DB_PORT", "5432")
DB_NAME = os.environ.get("DB_NAME", "postgres")
DB_USER = os.environ.get("DB_USER", "postgres")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "postgres")


@app.route("/api/v1/hello")
def hello():
    return "hello v3\n"


@app.route("/health")
def health():
    """Health check: try a trivial query against Postgres."""
    try:
        conn = psycopg2.connect(
            host=DB_HOST, port=DB_PORT, dbname=DB_NAME,
            user=DB_USER, password=DB_PASSWORD, connect_timeout=2,
        )
        cur = conn.cursor()
        cur.execute("SELECT 1")
        cur.fetchone()
        cur.close()
        conn.close()
        return jsonify(status="healthy"), 200
    except Exception as e:
        return jsonify(status="unhealthy", error=str(e)), 503


def handle_sigterm(signum, frame):
    print("SIGTERM received, shutting down gracefully...", flush=True)
    sys.exit(0)

signal.signal(signal.SIGTERM, handle_sigterm)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)