#!/usr/bin/env python3
"""Coteja un texto reescrito con su original: busca datos perdidos, datos nuevos y matices que desaparecen.

Uso:
    python comparar.py original.md reescrito.md
    python comparar.py original.md reescrito.md --json

Códigos de salida: 0 sin datos perdidos, 1 con datos perdidos, 2 uso incorrecto.
Señala sitios que hay que releer. No demuestra que el significado sea el mismo.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
MES = {m: i for i, m in enumerate(MESES, 1)} | {m[:3]: i for i, m in enumerate(MESES, 1)} | {"sept": 9, "setiembre": 9}
NUMEROS = {p: str(i) for i, p in enumerate(
    "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete "
    "dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete "
    "veintiocho veintinueve treinta".split())}
NUMEROS |= {"un": "1", "una": "1", "cuarenta": "40", "cincuenta": "50", "sesenta": "60", "setenta": "70",
            "ochenta": "80", "noventa": "90", "cien": "100", "quinientos": "500", "mil": "1000"}

NUMEROS_INVERSOS = {v: k for k, v in reversed(NUMEROS.items())}

LITERAL = re.compile(r"`+([^`\n]+)`+|(https?://[^\s<>\"'»)\]]+)|([\w.+-]+@[\w-]+\.[\w.-]*\w)")
CODIGO = re.compile(r"(?<![\w/-])[A-ZÁÉÍÓÚÑ]{1,6}[-/]?\d[\w/-]*\w|(?<![\w/-])\d{1,5}/\d{4}(?![\w/])")
FECHA = re.compile(rf"\b(\d{{1,2}})\.?º?\s+(?:de\s+)?({'|'.join(sorted(MES, key=len, reverse=True))})\b\.?", re.I)
FECHA_CIFRAS = re.compile(r"(?<![\d/-])(\d{1,2})([/-])(\d{1,2})(?:\2(\d{4}|\d{2}))?(?![\d/-])")
TELEFONO = re.compile(r"(?<![\d.,])(?:\+34\s?)?[6-9]\d(?:[ .-]?\d){7}(?!\d)")
NUMERO = re.compile(r"(?<![\w.,])\d{1,3}(?:[.\u00a0\u202f ]\d{3})+(?:,\d+)?(?!\d)|(?<![\w.,])\d+(?:[.,]\d+)*")
DECENAS = re.compile(r"\b(treinta|cuarenta|cincuenta|sesenta|setenta|ochenta|noventa) y (un[oa]?|dos|tres|cuatro|cinco|seis|siete|ocho|nueve)\b", re.I)
HORA = re.compile(r"(?<![\d:.,])0?(\d{1,2})(?::(\d\d)(?:\s?(?:h|horas))?|\s?(?:h|hs|hrs|horas?))(?![\w:])\.?", re.I)
SIEMPRE = re.compile(r"\b(?:24\s?[x/]\s?7|7\s?x\s?24)\b", re.I)
NOMBRE = re.compile(r"(?<=[\w,;] )([A-ZÁÉÍÓÚÑ]\w+)")

# Un matiz se da por perdido si el original lo marca y el texto nuevo no contiene ninguna marca de su grupo.
MATICES = {
    "duda": r"puede que|podrían?|quizás?|tal vez|probable\w*|a lo mejor|posible(?:mente|:| que)|creo|creemos|parece\w*|aproximad\w+"
            r"|en torno a|alrededor de|unos \d|unas \d|estima\w*|previs\w+|prevé\w*|no (?:es|está|son|están) (?:segur|confirmad)\w+"
            r"|sin confirmar|por confirmar|depende\w*",
    "excepción": r"salvo|excepto|a excepción|excluid\w+|exclu\w+|a menos que|sin perjuicio|no obstante|aunque|aun así|pero|sin embargo|excepcion\w+|conserva\w*"
                 r"|no (?:pued|podr|se aplic|tien)\w+",
    "límite": r"solo|sólo|solamente|únic\w+|exclusiv\w+|máxim\w+|mínim\w+|al menos|como mucho|como muy tarde|a más tardar|hasta"
              r"|más de|menos de|antes de|a partir de|improrrogable|no se puede ampliar|desde",
    "obligación": r"deb\w+|obliga\w+|tienen? que|tienes que|tendrán? que|hay que|habrá que|imprescindible|requisito\w*|necesari\w+|necesit\w+|exig\w+",
    "negación": r"no|nunca|ni|sin|ningun\w*|ningún|tampoco|jamás",
}

# Marcas que cambian a quién o cuándo afecta una oración. Se buscan oración por oración.
CONDICION = re.compile(r"(?<!\w)(?:si(?! no\b[,.])|salvo|excepto|a menos que|siempre que|solo|sólo|solamente|únicamente|en caso de|como máximo"
                       r"|como mínimo|al menos|hasta(?= \d| que| el| la| un| dos)|menos)(?!\w)", re.I)
# Marcas de que algo no es un hecho. Se buscan igual.
PREVISION = re.compile(r"(?<!\w)(?:estima\w*|previs\w+|prevé\w*|calcula\w*|en principio|en teoría|a falta de|puede que|quizás?|tal vez|probable\w*"
                       r"|a lo mejor|parece\w*|cre(?:o|emos)|no (?:sé|sabemos|se sabe)|(?:sin|por|falta) confirmar|no est[áa]n? confirmad\w+|falta(?= saber))(?!\w)", re.I)


def _numero(texto):
    """«14.500», «14 500» y «14500» son el mismo número; también «3,5» y «3.5»."""
    if re.fullmatch(r"\d{1,3}(?:[.\s]\d{3})+(?:,\d+)?", texto):
        texto = re.sub(r"[.\s]", "", texto)
    texto = texto.replace(",", ".")
    if texto.count(".") == 1:
        texto = texto.rstrip("0").rstrip(".")
    return texto.lstrip("0") or "0"


def extraer(texto):
    """Devuelve los datos de un texto: {tipo: {valor normalizado: forma escrita}}."""
    texto = unicodedata.normalize("NFC", texto)
    datos = {"literal": {}, "código": {}, "fecha": {}, "hora": {}, "número": {}, "nombre": {}}
    palabras = set()

    def guardar(tipo, clave, forma):
        datos[tipo].setdefault(clave, " ".join(forma.split()).rstrip("."))
        return " "

    texto = re.sub(r"^\s*(?:>\s*)?\d+[.)]\s+", "", texto, flags=re.M)  # números de una lista
    texto = LITERAL.sub(lambda m: guardar("literal", next(g for g in m.groups() if g).strip().rstrip(".,;:"), m.group(0).strip("`")), texto)
    texto = re.sub(r"[*#|]+|(?<!\w)_+|_+(?!\w)", " ", texto)
    texto = SIEMPRE.sub("24 horas", texto)
    texto = TELEFONO.sub(lambda m: guardar("número", re.sub(r"\D", "", m.group(0))[-9:], m.group(0)), texto)
    texto = FECHA.sub(lambda m: guardar("fecha", (int(m.group(1)), MES[m.group(2).lower()]), m.group(0)), texto)

    def en_cifras(m):
        dia, mes, anio = int(m.group(1)), int(m.group(3)), m.group(4)
        if not (1 <= dia <= 31 and 1 <= mes <= 12 and (anio or m.group(2) == "/")):
            return m.group(0)
        guardar("fecha", (dia, mes), m.group(0))
        return f" {anio if len(anio) == 4 else '20' + anio} " if anio else " "

    texto = FECHA_CIFRAS.sub(en_cifras, texto)
    texto = CODIGO.sub(lambda m: m.group(0) if re.fullmatch(r"[QT][1-4]", m.group(0)) else guardar("código", m.group(0).upper(), m.group(0)), texto)
    texto = DECENAS.sub(lambda m: str(int(NUMEROS[m.group(1).lower()]) + int(NUMEROS[m.group(2).lower()])), texto)
    texto = re.sub(r"(?<![\d:.,])(\d{1,2})(?= (?:a|y|o|-) \d{1,2}\s?h(?:oras)?\b)", r"\1 h", texto)  # «de 9 a 14 horas»
    texto = HORA.sub(lambda m: guardar("hora", f"{int(m.group(1))}:{m.group(2) or '00'}", m.group(0)), texto)
    for m in NUMERO.finditer(texto):
        guardar("número", _numero(m.group(0)), m.group(0))
    for m in re.finditer(r"[^\W\d_]+", texto):
        valor = NUMEROS.get(m.group(0).lower())
        if valor:
            palabras.add(valor)
            if m.group(0).lower() not in ("un", "una", "uno", "mil"):
                datos["número"].setdefault(valor, m.group(0))
    for m in NOMBRE.finditer(texto):
        guardar("nombre", m.group(1).lower(), m.group(1))
    return datos, palabras


def _sin_avisos(texto):
    """Quita los avisos para quien encarga el texto: un dato que solo está ahí se ha perdido para el lector."""
    return re.split(r"\n-{3,}[ \t]*\n\s*(?=(?:[-*] )?[«*]*(?:Falta en el original|No está claro|Puede sobrar|Ayudaría una imagen|Falta la lectura fácil))", texto)[0]


def _oraciones(texto):
    return [" ".join(o.split()) for o in re.split(r"(?<=[.!?;])\s+|\n\s*\n|\n(?=\s*[-*\d])", texto) if o.strip()]


def _raices(oracion):
    """Principio de las palabras con contenido y cifras: «autorización» y «autoriza» cuentan como la misma."""
    palabras = re.findall(r"[^\W\d_]{4,}|\d+", unicodedata.normalize("NFC", oracion).lower())
    return {p if p.isdigit() else p[:5] for p in palabras if not CONDICION.fullmatch(p) and not PREVISION.fullmatch(p)}


def marcas_perdidas(original, nuevo, marca, matices=()):
    """Trozos del original con una marca que no tienen pareja en el texto nuevo."""
    # Una pareja lleva también una marca, de este tipo o de los matices que se aceptan, y comparte palabras: ella o ella con la anterior.
    acepta = [marca] + [re.compile(rf"(?<!\w)(?:{MATICES[m]})(?!\w)", re.I) for m in matices]
    oraciones = _oraciones(nuevo)
    marcadas = [(_raices(o), _raices(o) | _raices(previa)) for previa, o in zip([""] + oraciones, oraciones) if any(p.search(o) for p in acepta)]
    perdidas = []
    for oracion in _oraciones(original):
        for m in marca.finditer(oracion):
            cerca = _raices(oracion[max(0, m.start() - 60):m.end() + 60])
            if len(cerca) >= 3 and not any(len(cerca & sola) >= max(2, len(cerca) * 0.3) or cerca & sola and len(cerca & junta) >= max(3, len(cerca) * 0.4) for sola, junta in marcadas):
                perdidas.append(" ".join(oracion[max(0, m.start() - 40):m.end() + 60].split()))
    return perdidas


def comparar(original, nuevo):
    nuevo = _sin_avisos(nuevo)
    (a, _), (b, sueltos) = extraer(original), extraer(nuevo)
    plano = " ".join(unicodedata.normalize("NFC", nuevo).lower().split())
    hallazgos = []

    def anotar(nivel, regla, dato, consejo):
        hallazgos.append({"nivel": nivel, "regla": regla, "dato": dato, "consejo": consejo})

    dias, dias_original = {str(d) for d, _ in b["fecha"]}, {str(d) for d, _ in a["fecha"]}
    meses = {m for _, m in b["fecha"]} | {i for m, i in MES.items() if re.search(rf"\b{m}\b", plano)}
    for tipo in ("literal", "código"):
        for clave, forma in a[tipo].items():
            if clave.lower() not in plano:
                anotar("error", f"{tipo} perdido", forma, "recupéralo tal como está en el original")
    for (dia, mes), forma in a["fecha"].items():
        if (dia, mes) not in b["fecha"] and not (str(dia) in b["número"] and mes in meses):
            anotar("error", "fecha perdida", forma, "recupera la fecha")
    for clave, forma in a["hora"].items():  # también una duración: «9h» y «9 horas»
        if clave not in b["hora"] and NUMEROS_INVERSOS.get(clave.split(":")[0], "-") not in plano.split():
            anotar("error", "hora perdida", forma, "recupera la hora o la duración")
    en_punto = {h.split(":")[0] for h in b["hora"].keys() - a["hora"].keys() if h.endswith(":00")}  # «después de las 9»
    for clave, forma in a["número"].items():
        if clave not in b["número"] and clave not in sueltos and clave not in dias | en_punto:
            anotar("error", "número perdido", forma, "recupera la cifra; no la cambies por «varios» o «muchos»")

    for (dia, mes), forma in b["fecha"].items():
        if (dia, mes) not in a["fecha"] and str(dia) not in a["número"]:
            anotar("aviso", "fecha nueva", forma, "comprueba que sale de un plazo del original")
    horas_original = {h.split(":")[0] for h in a["hora"]}
    for clave, forma in b["hora"].items():
        if clave not in a["hora"] and clave.split(":")[0] not in a["número"]:
            anotar("aviso", "hora nueva", forma, "comprueba que está en el original")
    for clave, forma in b["número"].items():
        if clave not in a["número"] and clave not in dias_original | horas_original and forma[0].isdigit():
            anotar("aviso", "número nuevo", forma, "comprueba que sale de un cálculo permitido")
    for tipo in ("literal", "código"):
        for clave, forma in b[tipo].items():
            if clave.lower() not in " ".join(original.lower().split()):
                anotar("aviso", f"{tipo} nuevo", forma, "comprueba que no lo has inventado")

    for clave, forma in a["nombre"].items():
        if not re.search(rf"\b{re.escape(clave)}", plano):
            anotar("aviso", "nombre perdido", forma, "si el lector lo necesita para actuar, recupéralo")
    for matiz, patron in MATICES.items():
        marca = re.compile(rf"(?<!\w)(?:{patron})(?!\w)", re.I)
        if marca.search(original) and not marca.search(nuevo):
            oracion = next(o for o in _oraciones(original) if marca.search(o))
            anotar("aviso", f"{matiz} perdida" if matiz != "límite" else "límite perdido",
                   oracion[:120] + ("…" if len(oracion) > 120 else ""), "comprueba que el texto nuevo dice lo mismo")
    for trozo in marcas_perdidas(original, nuevo, CONDICION, ("excepción", "límite")):
        anotar("aviso", "condición sin localizar", trozo, "busca en el texto nuevo a quién y cuándo afecta")
    for trozo in marcas_perdidas(original, nuevo, PREVISION):
        anotar("aviso", "duda sin localizar", trozo, "comprueba que el texto nuevo no lo da por hecho")
    return hallazgos


def main():
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    args = argparse.ArgumentParser(description="Coteja un texto reescrito con su original.")
    args.add_argument("original")
    args.add_argument("nuevo")
    args.add_argument("--json", action="store_true", help="salida en JSON")
    opciones = args.parse_args()
    try:
        original, nuevo = (Path(r).read_bytes().decode("utf-8-sig") for r in (opciones.original, opciones.nuevo))
    except (OSError, UnicodeDecodeError) as fallo:
        print(f"No puedo leer los textos: {fallo}", file=sys.stderr)
        return 2
    hallazgos = comparar(original, nuevo)
    errores = sum(h["nivel"] == "error" for h in hallazgos)
    if opciones.json:
        print(json.dumps(hallazgos, ensure_ascii=False, indent=2))
    else:
        for h in hallazgos:
            print(f"{h['nivel']:<5}  {h['regla']}: {h['dato']}  ->  {h['consejo']}")
        print(f"\n{errores} errores, {len(hallazgos) - errores} avisos. "
              "Relee también las condiciones y quién hace qué: el cotejo no detecta un cambio de sentido.")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
