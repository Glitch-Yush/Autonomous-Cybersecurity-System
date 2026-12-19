
import sqlite3
import json
from datetime import datetime

DATABASE = "database/audit.db"


def initialize_db():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            target TEXT NOT NULL,
            scan_date TEXT NOT NULL,
            status TEXT,
            total_open_ports INTEGER,
            open_ports TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_scan(result):

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO scans
        (target, scan_date, status, total_open_ports, open_ports)
        VALUES (?, ?, ?, ?, ?)
    """, (
        result["target"],
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        result["status"],
        result["total_open_ports"],
        json.dumps(result["open_ports"])
    ))

    connection.commit()
    connection.close()


def get_scans():

    connection = sqlite3.connect(DATABASE)

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM scans ORDER BY id DESC")

    scans = [dict(row) for row in cursor.fetchall()]

    connection.close()

    return scans
