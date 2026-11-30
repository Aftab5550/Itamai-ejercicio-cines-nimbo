"""La base de datos: un fichero SQLite, cines.db, en esta misma carpeta."""
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB_PATH = HERE / "cines.db"


def create_fresh(path=DB_PATH):
    """Borra la base de datos, la crea de nuevo y carga los cines de data/cinemas.csv."""
    if path.exists():
        path.unlink()
    conn = sqlite3.connect(str(path))
    conn.executescript((HERE / "schema.sql").read_text(encoding="utf-8"))
    with open(HERE / "data" / "cinemas.csv", encoding="utf-8", newline="") as f:
        rows = [
            (int(r["id"]), r["name"], r["box_office_code"], float(r["normal_price"]))
            for r in csv.DictReader(f)
        ]
    conn.executemany(
        "INSERT INTO cinemas (id, name, box_office_code, normal_price) VALUES (?, ?, ?, ?)", rows
    )
    conn.commit()
    return conn
