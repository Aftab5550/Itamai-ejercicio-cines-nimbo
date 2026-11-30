"""Un solo comando para todo:  python3 run.py   (en Windows: py run.py)

Como esto es una simulación en tu ordenador:
  1. crea la base de datos vacía (cines.db),
  2. arranca la web de Butaquia en tu ordenador,
  3. pasa el robot por cada noche de la semana (del lunes 23 al domingo 29 de noviembre),
  4. genera el informe semanal en salida/informe_semanal.txt.
"""
import sys
from datetime import date, timedelta
from pathlib import Path

import db
import report
import robot
from butaquia_web import server as butaquia

HERE = Path(__file__).resolve().parent
WEEK_START = date(2026, 11, 23)  # lunes
REPORT_PATH = HERE / "salida" / "informe_semanal.txt"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")  # que los acentos no rompan nada en Windows

    print("1/4 Creando la base de datos vacía...")
    conn = db.create_fresh()

    print("2/4 Arrancando la web de Butaquia en tu ordenador...")
    site, base_url = butaquia.start_in_background()

    try:
        print("3/4 Pasando el robot por cada noche de la semana...")
        for i in range(7):
            day = WEEK_START + timedelta(days=i)
            count = robot.download_day(conn, base_url, day.isoformat())
            print(f"    {report.DAY_NAMES[day.weekday()]} {day.day}/{day.month}: {count} cines descargados")

        print("4/4 Generando el informe...")
        text = report.build_report(conn, WEEK_START)
        REPORT_PATH.parent.mkdir(exist_ok=True)
        REPORT_PATH.write_text(text, encoding="utf-8")
    finally:
        site.shutdown()
        conn.close()

    print()
    print(text)
    print(f"Informe guardado en {REPORT_PATH.relative_to(HERE)}")


if __name__ == "__main__":
    main()
