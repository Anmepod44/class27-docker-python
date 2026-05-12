import os
import psycopg2
from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

DB_CONFIG = {
    "host":     os.environ.get("DB_HOST", "localhost"),
    "port":     os.environ.get("DB_PORT", 5432),
    "dbname":   os.environ.get("DB_NAME", "class27"),
    "user":     os.environ.get("DB_USER", "class27user"),
    "password": os.environ.get("DB_PASSWORD", "class27pass"),
}

def get_conn():
    return psycopg2.connect(**DB_CONFIG)

def init_db():
    """Create scores table if it doesn't exist."""
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS scores (
                        id        SERIAL PRIMARY KEY,
                        player    VARCHAR(50) NOT NULL DEFAULT 'Anonymous',
                        score     INTEGER NOT NULL,
                        level     INTEGER NOT NULL DEFAULT 1,
                        created_at TIMESTAMPTZ DEFAULT NOW()
                    )
                """)
            conn.commit()
    except Exception as e:
        app.logger.warning(f"DB init skipped: {e}")

# ── Routes ────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/discovery")
def discovery():
    return render_template("discovery.html")

@app.route("/status")
def status():
    """Health check endpoint — returns DB connectivity status."""
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version()")
                version = cur.fetchone()[0]
        return jsonify({
            "web": "ok",
            "db":  "ok",
            "db_version": version.split(",")[0]
        })
    except Exception as e:
        return jsonify({
            "web": "ok",
            "db":  "error",
            "error": str(e)
        }), 500

@app.route("/api/scores", methods=["GET"])
def get_scores():
    """Return top 10 scores."""
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT player, score, level, created_at
                    FROM scores
                    ORDER BY score DESC
                    LIMIT 10
                """)
                rows = cur.fetchall()
        return jsonify([
            {"player": r[0], "score": r[1], "level": r[2],
             "date": r[3].strftime("%Y-%m-%d %H:%M")}
            for r in rows
        ])
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/scores", methods=["POST"])
def save_score():
    """Save a score. Body: { player, score, level }"""
    data = request.get_json(silent=True) or {}
    player = str(data.get("player", "Anonymous"))[:50]
    score  = int(data.get("score", 0))
    level  = int(data.get("level", 1))
    try:
        with get_conn() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO scores (player, score, level) VALUES (%s, %s, %s)",
                    (player, score, level)
                )
            conn.commit()
        return jsonify({"status": "saved"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ── Boot ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
