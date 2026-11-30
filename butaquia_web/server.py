"""Simulación de la web de Butaquia, la ticketera que vende las entradas de Cines Nimbo.

Esta web NO es nuestra: en la vida real es de otra empresa y solo veríamos sus páginas.
No cambies este fichero ni leas sus datos directamente desde nuestro código.

Para verla en el navegador:
    python3 butaquia_web/server.py        (en Windows: py butaquia_web/server.py)
y abre la dirección que aparece en pantalla.
"""
import html
import json
import sys
import threading
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
with open(HERE / "butaquia_data.json", encoding="utf-8") as _f:
    DATA = json.load(_f)["cines"]

DAY_NAMES = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
          "septiembre", "octubre", "noviembre", "diciembre"]


def fmt_int(n):
    return f"{n:,}".replace(",", ".")


def fmt_eur(cents):
    s = f"{cents / 100:,.2f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".") + " €"


def long_date(iso):
    d = date.fromisoformat(iso)
    return f"{DAY_NAMES[d.weekday()]} {d.day} de {MONTHS[d.month - 1]} de {d.year}"


def page(title, body):
    return (
        "<!doctype html>\n<html lang=\"es\">\n<head>\n<meta charset=\"utf-8\">\n"
        f"<title>{html.escape(title)}</title>\n"
        "<link rel=\"stylesheet\" href=\"/estilo.css\">\n</head>\n<body>\n"
        f"{body}\n"
        "<footer>Butaquia · Los datos de cada día se cierran por la noche</footer>\n"
        "</body>\n</html>\n"
    )


def index_page():
    dates = sorted(next(iter(DATA.values()))["dias"])
    head = "".join(f"<th>{date.fromisoformat(d).day}/{date.fromisoformat(d).month}</th>" for d in dates)
    rows = []
    for code, cinema in DATA.items():
        cells = "".join(f"<td><a href=\"/cine/{code}/ventas?fecha={d}\">ver</a></td>" for d in dates)
        rows.append(f"<tr><th>{html.escape(cinema['nombre'])} <small>{code}</small></th>{cells}</tr>")
    body = (
        "<header class=\"barra\"><span class=\"marca\">Butaquia</span> "
        "<span class=\"seccion\">Panel de cines</span></header>\n<main>\n"
        "<h1>Cines Nimbo</h1>\n<p>Ventas por cine y día.</p>\n"
        f"<table class=\"indice\">\n<tr><th>Cine</th>{head}</tr>\n" + "\n".join(rows) + "\n</table>\n</main>"
    )
    return page("Butaquia · Cines Nimbo", body)


def sessions_table(sessions):
    rows = []
    for s in sessions:
        state = "Cancelada · reembolsada" if s["cancelada"] else "Realizada"
        css = " class=\"cancelada\"" if s["cancelada"] else ""
        rows.append(
            f"<tr{css}><td>{s['hora']}</td><td>Sala {s['sala']}</td><td>{fmt_int(s['entradas'])}</td>"
            f"<td>{fmt_eur(s['importe_cent'])}</td><td>{state}</td></tr>"
        )
    return (
        "<h2>Sesiones</h2>\n<table class=\"sesiones\">\n"
        "<tr><th>Hora</th><th>Sala</th><th>Entradas</th><th>Importe</th><th>Estado</th></tr>\n"
        + "\n".join(rows) + "\n</table>"
    )


def sales_page(code, day):
    cinema = DATA[code]
    sessions = cinema["dias"][day]
    tickets = sum(s["entradas"] for s in sessions)
    total = sum(s["importe_cent"] for s in sessions)
    refunded = [s for s in sessions if s["cancelada"]]
    refund_tickets = sum(s["entradas"] for s in refunded)
    refund_total = sum(s["importe_cent"] for s in refunded)
    name = html.escape(cinema["nombre"])

    if cinema["panel"] == 2:
        cards = [
            f"<div class=\"tarjeta\"><span class=\"etiqueta\">Entradas vendidas</span> "
            f"<strong id=\"entradas\">{fmt_int(tickets)}</strong></div>",
            f"<div class=\"tarjeta\"><span class=\"etiqueta\">Recaudación</span> "
            f"<strong id=\"recaudacion\">{fmt_eur(total)}</strong></div>",
        ]
        if refunded:
            cards += [
                f"<div class=\"tarjeta\"><span class=\"etiqueta\">Entradas reembolsadas</span> "
                f"<strong id=\"entradas-reembolsadas\">{fmt_int(refund_tickets)}</strong></div>",
                f"<div class=\"tarjeta\"><span class=\"etiqueta\">Reembolsos (sesiones canceladas)</span> "
                f"<strong id=\"reembolsos\">{fmt_eur(refund_total)}</strong></div>",
            ]
        summary = "<section class=\"tarjetas\">\n" + "\n".join(cards) + "\n</section>"
        header = ("<header class=\"barra barra-nueva\"><span class=\"marca\">Butaquia</span> "
                  "<span class=\"seccion\">Panel de cine</span></header>")
    else:
        rows = [
            f"<tr><th>Entradas vendidas</th><td id=\"entradas\">{fmt_int(tickets)}</td></tr>",
            f"<tr><th>Total ventas</th><td id=\"total-ventas\">{fmt_eur(total)}</td></tr>",
        ]
        if refunded:
            rows += [
                f"<tr><th>Entradas reembolsadas</th><td id=\"entradas-reembolsadas\">{fmt_int(refund_tickets)}</td></tr>",
                f"<tr><th>Reembolsos (sesiones canceladas)</th><td id=\"reembolsos\">{fmt_eur(refund_total)}</td></tr>",
            ]
        summary = "<table class=\"resumen\">\n" + "\n".join(rows) + "\n</table>"
        header = ("<header class=\"barra\"><span class=\"marca\">Butaquia</span> "
                  "<span class=\"seccion\">Panel de cine</span></header>")

    body = (
        f"{header}\n<main>\n<p class=\"migas\"><a href=\"/\">Todos los cines</a></p>\n"
        f"<h1>{name}</h1>\n<p class=\"fecha\">Ventas del {long_date(day)}</p>\n"
        f"{summary}\n{sessions_table(sessions)}\n</main>"
    )
    return page(f"Butaquia · Ventas · {cinema['nombre']} · {day}", body)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        parts = [p for p in url.path.split("/") if p]
        if not parts:
            return self.send(200, index_page())
        if parts == ["estilo.css"]:
            return self.send(200, (HERE / "estilo.css").read_text(encoding="utf-8"), "text/css")
        if len(parts) == 3 and parts[0] == "cine" and parts[2] == "ventas":
            code = parts[1]
            day = parse_qs(url.query).get("fecha", [""])[0]
            if code in DATA and day in DATA[code]["dias"]:
                return self.send(200, sales_page(code, day))
        return self.send(404, page("Butaquia · Página no encontrada",
                                   "<main><h1>Página no encontrada</h1></main>"))

    def send(self, status, text, content_type="text/html"):
        body = text.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # sin mensajes por cada visita


def start_in_background():
    """Arranca la web en tu ordenador, en un puerto libre. Devuelve (servidor, dirección)."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server, f"http://127.0.0.1:{server.server_address[1]}"


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    try:
        server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    except OSError:
        sys.exit(f"El puerto {port} está ocupado. Prueba con otro, por ejemplo: python3 butaquia_web/server.py 8766")
    print(f"Web de Butaquia en http://127.0.0.1:{port}  (Ctrl+C para pararla)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nWeb parada.")
