from flask import Flask, jsonify
from sqlalchemy import create_engine, text
import os


app = Flask(__name__)


DB_USER = os.getenv("MYSQL_USER", "appuser")
DB_PASS = os.getenv("MYSQL_PASSWORD", "apppassword")
DB_NAME = os.getenv("MYSQL_DATABASE", "appdb")
DB_HOST = os.getenv("MYSQL_HOST", "db") # service name from docker-compose
DB_PORT = os.getenv("MYSQL_PORT", "3306")


engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")


@app.get("/")
def index():
 return jsonify({"message": "Hello from Flask + MySQL!"})


@app.get("/health")
def health():
 try:
  with engine.connect() as conn:
   conn.execute(text("SELECT 1"))
  return jsonify({"status": "ok"}), 200
 except Exception as e:
  return jsonify({"status": "error", "detail": str(e)}), 500


@app.get("/users")
def users():
 with engine.connect() as conn:
  rows = conn.execute(text("SELECT id, name FROM users ORDER BY id"))
  data = [{"id": r[0], "name": r[1]} for r in rows]
 return jsonify(data)


if __name__ == "__main__":
 app.run(host="0.0.0.0", port=5000)