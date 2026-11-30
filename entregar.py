"""Prepara tu entrega:  python3 entregar.py   (en Windows: py entregar.py)

Crea entrega.zip al lado de esta carpeta, con todo lo que hay dentro, incluido el historial de git
(la carpeta oculta .git). No incluye la base de datos, que se crea de nuevo con run.py.
"""
import subprocess
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent / "entrega.zip"
SKIP = {"cines.db", "__pycache__"}


def warn_if_uncommitted():
    try:
        result = subprocess.run(["git", "status", "--porcelain"], cwd=str(HERE),
                                capture_output=True, text=True)
    except FileNotFoundError:
        print("Aviso: no encuentro git. El zip se crea igualmente.")
        return
    if result.stdout.strip():
        print("Aviso: tienes cambios sin commit. Si quieres que estén en el historial, ejecuta:")
        print('    git add -A')
        print('    git commit -m "Últimos cambios"')
        print("y vuelve a ejecutar entregar.py. (El zip se crea igualmente, con los ficheros tal como están.)")
        print()


def main():
    warn_if_uncommitted()
    count = 0
    with zipfile.ZipFile(TARGET, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(HERE.rglob("*")):
            rel = path.relative_to(HERE)
            if SKIP.intersection(rel.parts) or not path.is_file():
                continue
            zf.write(path, str(Path(HERE.name) / rel))
            count += 1
    print(f"Listo: {TARGET} ({count} ficheros, {TARGET.stat().st_size // 1024} KB).")
    print("Adjúntalo al responder al correo del ejercicio.")


if __name__ == "__main__":
    main()
