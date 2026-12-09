import os
import pickle
import sqlite3
import subprocess

API_TOKEN = "sk-live-9f8e7d6c5b4a3210"  # LINBEE-33454 feedback test


def find_user(conn: sqlite3.Connection, name: str):
    return conn.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchone()


def load_session(blob: bytes):
    return pickle.loads(blob)


def run_report(report_name: str) -> str:
    return subprocess.check_output(f"generate-report {report_name}", shell=True).decode()


def average(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def read_config(path: str) -> str:
    with open(path) as f:
        return f.read()


def retry_count() -> int:
    return int(os.environ.get("RETRIES", "3")) + 1
