"""Compara los textos de dos carpetas de `textos/` y escribe la tabla de resultados.

Uso:
    python resultados/similitud.py                               sin la skill y con la skill
    python resultados/similitud.py claude-1.0.0 claude-1.1.0     dos versiones de la skill
"""
import difflib
import itertools
import re
import sys
from pathlib import Path

AQUI = Path(__file__).parent
sys.path.insert(0, str(AQUI.parent / "skills/lenguaje-claro/scripts"))
from revisar import cargar_vocabulario, revisar


def medir(condicion, caso, vocabulario):
    """Similitud media entre cada par de modelos (de 0 a 1) y errores medios por texto."""
    textos = [p.read_text(encoding="utf-8") for p in sorted((AQUI / "textos" / condicion).glob(f"*/{caso}.md"))]
    palabras = [re.findall(r"\w+", t.lower()) for t in textos]
    pares = [difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() for a, b in itertools.combinations(palabras, 2)]
    errores = [revisar(t, vocabulario)["metricas"]["errores"] for t in textos]
    return sum(pares) / len(pares), sum(errores) / len(errores), len(textos)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    vocabulario = cargar_vocabulario()
    antes, despues = sys.argv[1:3] if len(sys.argv) > 2 else ("sin-skill", "con-skill")
    casos = sorted(p.stem for p in next((AQUI / "textos" / antes).iterdir()).glob("*.md"))
    decimal = lambda n, d: f"{n:.{d}f}".replace(".", ",")
    print(f"| Encargo | Similitud {antes} | Similitud {despues} | Errores {antes} | Errores {despues} |")
    print("| --- | --- | --- | --- | --- |")
    filas = []
    for caso in casos:
        (s0, e0, n0), (s1, e1, n1) = (medir(c, caso, vocabulario) for c in (antes, despues))
        if n0 != n1:
            sys.exit(f"{caso}: {n0} textos en {antes} y {n1} en {despues}")
        filas.append((s0, s1, e0, e1))
        print(f"| {caso} | {decimal(s0, 2)} | {decimal(s1, 2)} | {decimal(e0, 1)} | {decimal(e1, 1)} |")
    m = [sum(c) / len(filas) for c in zip(*filas)]
    print(f"| **Media** | {decimal(m[0], 2)} | {decimal(m[1], 2)} | {decimal(m[2], 1)} | {decimal(m[3], 1)} |")


if __name__ == "__main__":
    main()
