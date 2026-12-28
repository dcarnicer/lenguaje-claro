#!/usr/bin/env python3
"""Revisor determinista de lenguaje claro en español de España.

Uso:
    python revisar.py texto.md            informe legible
    python revisar.py texto.md --json     informe para comparar textos o modelos
    python revisar.py -                   lee de la entrada estándar

Códigos de salida: 0 sin errores, 1 con errores, 2 uso incorrecto.
Solo usa la biblioteca estándar. El vocabulario está en references/vocabulario.md.
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

# Criterios de esta skill. La norma no fija límites numéricos.
MAX_PALABRAS_ORACION = 30
MEDIA_PALABRAS_ORACION = 20
MAX_ORACIONES_PARRAFO = 5
MAX_PALABRAS_PARRAFO = 100
PALABRAS_CON_INDICE = 2000

SIN_ALTERNATIVA = "\uFFFC"  # marca una imagen sin texto alternativo

VOCABULARIO = Path(__file__).resolve().parent.parent / "references" / "vocabulario.md"

PALABRA = re.compile(r"[^\W_]+(?:[-'’./][^\W_]+)*")
ABREVIATURAS = re.compile(
    r"\b(?:[Pp]\. ?ej|[Ss]r|[Ss]ra|[Ss]res|[Dd]r|[Dd]ra|[Aa]rts?|[Nn]úm|[Pp]ágs?|[Aa]prox|[Rr]ef|[Vv]ol|[Cc]ap|[UuVv]ds?|[Dd]ña|EE|UU"
    # Una letra suelta es la inicial de un nombre, salvo que sea la de un sitio o una opción: «la escalera B.»
    r"|" + "".join(f"(?<!{p} )" for p in "opción plan grupo tipo fase anexo escalera portal bloque puerta planta sala zona letra clase categoría vitamina la el".split())
    + r"[A-ZÑ]|[np](?=\.\s*\d))\."
)
FIN_ORACION = re.compile(r"(?<=[.!?…])[»)\]]*\s+(?=[«¿¡(\[]*[A-ZÁÉÍÓÚÜÑ0-9])")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55]")
GERUNDIO = re.compile(r",\s+(\w{2,}(?:ando|iendo|yendo))\b", re.I)
NO_GERUNDIO = {"cuando", "comando", "mando", "bando", "blando", "fernando", "estando", "habiendo"}
PASIVA = re.compile(
    r"\b(?:fue|fueron|será|serán|sido|siendo|sería|serían|ser)\s+(?:\w+mente\s+)?"
    r"(\w+(?:ado|ada|ados|adas|ido|ida|idos|idas)|hech[oa]s?|escrit[oa]s?|abiert[oa]s?|"
    r"dich[oa]s?|vist[oa]s?|puest[oa]s?|resuelt[oa]s?|devuelt[oa]s?)\b",
    re.I,
)
NO_PASIVA = {"adecuado", "adecuada", "adecuados", "adecuadas", "debido", "debida", "demasiado", "sido"}
HABER = re.compile(r"\b(?:he|has|ha|hemos|habéis|han|hab\w+)\s+$", re.I)
SIGLA = re.compile(r"(?<![\w/.-])(?![KMGT]B\b)[A-ZÁÉÍÓÚÑ]{2,6}(?![\w/]|-\w|\s?\d|\.\w)")
PLURAL = re.compile(r"\b(?:vosotr[oa]s|vuestr[oa]s?|\w{2,}[áé]is)\b", re.I)
MARCAS_TU = re.compile(r"\b(tú|tu|tus|ti|contigo|puedes|debes|tienes|quieres|necesitas)\b", re.I)
MARCAS_USTED = re.compile(r"\b(usted|ustedes|uds?\.|vds?\.|le informamos|les informamos|le rogamos)(?!\w)", re.I)


def cargar_vocabulario(ruta=VOCABULARIO):
    """Convierte las tablas de vocabulario.md en patrones."""
    reglas, seccion = [], ""
    for linea in ruta.read_text(encoding="utf-8-sig").splitlines():
        if linea.startswith("## "):
            seccion = linea[3:].strip().lower()
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if not linea.startswith("|") or len(celdas) != 3 or celdas[2] not in ("error", "aviso"):
            continue
        formas = sorted((f.strip() for f in celdas[0].split(";") if f.strip()), key=len, reverse=True)
        reglas.append((seccion, celdas[1], celdas[2], re.compile("|".join(map(_patron, formas)), re.I)))
    return reglas


def cargar_protegidos(ruta=VOCABULARIO):
    """Patrón con los nombres de «Nombres protegidos». Distingue mayúsculas."""
    nombres = sorted((n for grupo in cargar_lista("Nombres protegidos", ruta) for n in grupo), key=len, reverse=True)
    return re.compile(r"(?<!\w)(?:" + "|".join(map(re.escape, nombres)) + r")(?!\w)") if nombres else None


def cargar_lista(titulo, ruta=VOCABULARIO):
    """Elementos de lista de un apartado de vocabulario.md, separados por «;»."""
    seccion = re.search(rf"^## {titulo}\n(.*?)(?=^## |\Z)", ruta.read_text(encoding="utf-8-sig"), re.S | re.M)
    lineas = [l[2:] for l in (seccion.group(1) if seccion else "").splitlines() if l.startswith("- ")]
    return [[e.strip() for e in l.split(";") if e.strip()] for l in lineas]


def _patron(forma):
    p = re.escape(unicodedata.normalize("NFC", forma)).replace(r"\ ", r"\s+")
    p = p.replace(r"\{inf\}", r"\w+(?:ar|er|ir|ír)(?:l[aeo]s?|se)?")
    p = p.replace(r"\{nom\}", r"\w+(?:ción|sión|miento)")
    p = p.replace(r"\{fin\}", r"(?=\s*(?:[.,;:)]|$))")
    p = p.replace(r"\{\.\.\.\}", r"[^.;:]{1,120}?").replace(r"\*", r"\w*")
    return (r"(?<!\w)" if forma[0].isalnum() else "") + p + (r"(?!\w)" if forma[-1].isalnum() or forma[-1] in "*}" else "")


def _limpiar(texto):
    """Quita el marcado y sustituye los literales. Conserva los saltos de línea."""
    saltos = lambda m: "Código" + "\n" * m.group(0).count("\n")
    texto = re.sub(r"(`+)(?!`).+?(?<!`)\1(?!`)", saltos, texto, flags=re.S)
    texto = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group(0).count("\n"), texto, flags=re.S)
    texto = re.sub(r"!\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1).strip() or SIN_ALTERNATIVA, texto)  # antes que los enlaces, que pueden contener imágenes
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)
    texto = re.sub(r"<?https?://[^\s>)]+>?", "URL", texto)
    texto = re.sub(r"</?[a-zA-Z][^>]*>", "", texto)
    return re.sub(r"\*\*|__|(?<!\w)[*_](?=\S)|(?<=\S)[*_](?!\w)", "", texto)


def bloques(texto):
    """Devuelve (tipo, línea inicial, texto) de cada bloque de prosa en Markdown."""
    salida, actual, tipo, inicio = [], [], None, 0
    valla = None

    def cerrar():
        nonlocal actual, tipo
        if actual:
            salida.append((tipo, inicio, _limpiar("\n".join(actual))))
        actual, tipo = [], None

    lineas = texto.splitlines()
    salto = 0
    if lineas and lineas[0].strip() == "---" and "---" in [l.strip() for l in lineas[1:]]:
        salto = [l.strip() for l in lineas[1:]].index("---") + 2
    for n, linea in enumerate(lineas, 1):
        limpia = linea.strip()
        marca = re.match(r"(`{3,}|~{3,})", limpia)
        if n <= salto:
            continue
        if valla:
            if marca and limpia.startswith(valla) and not limpia.strip(valla[0]):
                valla = None
            continue
        if marca:
            cerrar()
            valla = marca.group(1)
        elif not limpia or limpia.startswith(">") or re.fullmatch(r"([-*_]\s*){3,}", limpia):
            cerrar()
        elif re.match(r"#{1,6}\s", limpia):
            cerrar()
            salida.append(("título", n, _limpiar(limpia.lstrip("#").strip())))
        elif limpia.startswith("|"):
            cerrar()
            if not re.fullmatch(r"[|\s:-]+", limpia):
                salida.append(("tabla", n, _limpiar(limpia.strip("|"))))
        elif re.match(r"([-*+]|\d+[.)])\s+", limpia):
            cerrar()
            tipo, inicio = "elemento", n
            actual = [re.sub(r"^([-*+]|\d+[.)])\s+(\[[ xX]\]\s+)?", "", limpia)]
        else:
            if not actual:
                tipo, inicio = "párrafo", n
            actual.append(limpia)
    cerrar()
    return salida


def oraciones(texto):
    protegido = ABREVIATURAS.sub(lambda m: m.group(0).replace(".", "\0"), texto)
    pos, partes = 0, []
    for corte in FIN_ORACION.finditer(protegido):
        partes.append((pos, texto[pos:corte.start()]))
        pos = corte.end()
    partes.append((pos, texto[pos:]))
    return [(p, o, len(PALABRA.findall(o))) for p, o in partes if PALABRA.search(o)]


def silabas(palabra):
    """Cuenta sílabas: dos vocales abiertas, o una cerrada con tilde, forman hiato."""
    p = re.sub(r"qu(?=[eiéí])|gu(?=[eiéí])", "q", palabra.lower())
    p = re.sub(r"y$", "i", p)
    total = 0
    for grupo in re.findall(r"[aeiouáéíóúü]+", p):
        total += 1
        for a, b in zip(grupo, grupo[1:]):
            if a in "íú" or b in "íú" or (a in "aeoáéó" and b in "aeoáéó"):
                total += 1
    return max(total, 1)


def revisar(texto, reglas=None):
    texto = unicodedata.normalize("NFC", texto)
    reglas = cargar_vocabulario() if reglas is None else reglas
    protegidos = cargar_protegidos()
    hallazgos, largos, palabras_prosa = [], [], []

    def anotar(nivel, regla, base, bloque, pos, extracto, consejo):
        linea = base + bloque[:pos].count("\n")
        extracto = " ".join(extracto.split())
        hallazgos.append({"nivel": nivel, "regla": regla, "linea": linea,
                          "extracto": extracto[:90] + ("…" if len(extracto) > 90 else ""), "consejo": consejo})

    lista = bloques(texto)
    for tipo, base, bloque in lista:
        sin_citas = re.sub(r"«[^»]*»", lambda m: re.sub(r"[^\n]", " ", m.group(0)), bloque)
        if protegidos:
            sin_citas = protegidos.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), sin_citas)
        for seccion, usa, nivel, patron in reglas:
            for m in patron.finditer(sin_citas):
                if m.group(0).lower() == "dicho" and HABER.search(sin_citas[:m.start()]):
                    continue  # «ha dicho» es el verbo «decir»
                anotar(nivel, seccion, base, bloque, m.start(), m.group(0), f"usa: {usa}")

        for patron, regla, consejo in (
            (r"[\"“”][^\"“”\n]+[\"“”]", "comillas", "usa «comillas latinas»; para literales, `código`"),
            (r"[—–]", "raya", "usa coma, paréntesis, dos puntos o una oración nueva"),
            (r"\d%", "porcentaje", "deja un espacio: 25 %"),
            (r"\b\d+(?:,\d+)?(?:[KMGT]B|ms|k[gm]|€)(?!\w)", "unidades", "deja un espacio: 50 MB"),
            (r"\b\d+(?:,\d+)?\s?(?:s|h|min|hs|hrs)\b", "unidades", "escribe el tiempo en palabra: 30 segundos"),
            (r"\b0\d:\d\d\b", "horas", "quita el cero inicial: 9:00"),
            (r"\b\d+\.\d{1,2}\s?(?:%|€|euros?\b)", "decimales", "usa coma decimal: 3,5 %"),
            (r"\b[A-ZÑ]{2,}s\b", "plural de siglas", "las siglas no cambian en plural: las API"),
            (r"\b\d{1,2} de (?:Enero|Febrero|Marzo|Abril|Mayo|Junio|Julio|Agosto|Septiembre|Octubre|Noviembre|Diciembre)\b",
             "mayúsculas", "los meses van en minúscula"),
        ):
            for m in re.finditer(patron, sin_citas):
                anotar("error", regla, base, bloque, m.start(), m.group(0), consejo)
        for m in re.finditer(SIN_ALTERNATIVA, bloque):
            anotar("error", "imágenes", base, bloque, m.start(), "imagen sin texto alternativo", "escribe entre los corchetes lo que muestra la imagen")
        for m in EMOJI.finditer(bloque):
            anotar("error", "emojis", base, bloque, m.start(), m.group(0), "elimínalo")
        for cierre, apertura in (("?", "¿"), ("!", "¡")):
            if sin_citas.replace("!=", "").count(cierre) > sin_citas.count(apertura):
                anotar("error", "signos de apertura", base, bloque, bloque.find(cierre), bloque, f"falta {apertura}")
        for m in re.finditer(r"\b\d{1,3}(?:\.\d{3})+\b(?!\.\d)", sin_citas):
            anotar("aviso", "millares", base, bloque, m.start(), m.group(0), "separa los millares con espacio: 12 500")
        for m in re.finditer(r"(?<![\d.,])[1-9]\d{4,}(?=\s?(?:€|euros?\b))", sin_citas):
            anotar("aviso", "millares", base, bloque, m.start(), m.group(0), "separa los millares con espacio: 12 500")
        for m in re.finditer(r"(?<!\d)(?<!\d\s)[1-9]\s\d{3}(?!\d|[\s.]\d)", sin_citas):
            anotar("aviso", "millares", base, bloque, m.start(), m.group(0), "con cuatro cifras no hay espacio: 4500")

        if tipo == "título":
            resto = [p for p in PALABRA.findall(bloque)[1:] if len(p) > 3]
            altas = [p for p in resto if p[0].isupper() and not p.isupper()]
            if len(altas) >= 2 and len(altas) > len(resto) / 2:
                anotar("aviso", "mayúsculas", base, bloque, 0, bloque, "en los títulos, mayúscula solo en la primera palabra y los nombres propios")
            if bloque.rstrip().endswith((".", ":")):
                anotar("error", "títulos", base, bloque, 0, bloque, "los títulos no llevan punto ni dos puntos al final")
        if tipo not in ("párrafo", "elemento"):
            continue

        for m in PLURAL.finditer(sin_citas):
            anotar("aviso", "tratamiento", base, bloque, m.start(), m.group(0), "escribe a una sola persona: «podrás», no «podréis»")
        for m in GERUNDIO.finditer(sin_citas):
            if m.group(1).lower() not in NO_GERUNDIO:
                anotar("aviso", "gerundio", base, bloque, m.start(1), m.group(1), "si no responde a «¿cómo?», usa «y» + verbo o una oración nueva")
        for m in PASIVA.finditer(sin_citas):
            if m.group(1).lower() not in NO_PASIVA:
                anotar("aviso", "pasiva", base, bloque, m.start(), m.group(0), "di quién hace la acción, o usa «se» + verbo si no se sabe")

        frases = oraciones(bloque)
        for pos, frase, n in frases:
            largos.append(n)
            palabras_prosa += PALABRA.findall(frase)
            if n > MAX_PALABRAS_ORACION:
                anotar("error", "oración larga", base, bloque, pos, frase, f"{n} palabras; el máximo es {MAX_PALABRAS_ORACION}")
            if len(re.findall(r"\b\w{3,}mente\b", frase, re.I)) > 1:
                anotar("aviso", "adverbios", base, bloque, pos, frase, "deja como máximo un adverbio en -mente")
        total = sum(n for *_, n in frases)
        if len(frases) > MAX_ORACIONES_PARRAFO or total > MAX_PALABRAS_PARRAFO:
            anotar("error", "párrafo largo", base, bloque, 0, bloque,
                   f"{len(frases)} oraciones y {total} palabras; el máximo es {MAX_ORACIONES_PARRAFO} y {MAX_PALABRAS_PARRAFO}")

    prosa = [(b, re.sub(r"«[^»]*»", lambda m: " " * len(m.group(0)), t)) for _, b, t in lista]
    tu = next(((b, t, m) for b, t in prosa for m in [MARCAS_TU.search(t)] if m), None)
    usted = next(((b, t, m) for b, t in prosa for m in [MARCAS_USTED.search(t)] if m), None)
    if tu and usted:
        anotar("error", "tratamiento", usted[0], usted[1], usted[2].start(), usted[2].group(0),
               f"mezclas tú («{tu[2].group(0)}», línea {tu[0]}) y usted; elige uno")

    for grupo in cargar_lista("Sinónimos que no se mezclan"):
        usados = []
        for variantes in grupo:
            patron = re.compile("|".join(_patron(v.strip()) for v in variantes.split(",")), re.I)
            uso = next(((b, t, m) for b, t in prosa for m in [patron.search(t)] if m), None)
            if uso:
                usados.append(uso)
        if len(usados) > 1:
            usados.sort(key=lambda u: (u[0], u[2].start()))
            b, t, m = usados[1]
            anotar("aviso", "sinónimos", b, t, m.start(), m.group(0),
                   f"si es lo mismo que «{usados[0][2].group(0)}» (línea {usados[0][0]}), usa siempre la misma palabra")

    conocidas = {s for grupo in cargar_lista("Siglas conocidas") for s in grupo}
    entero = "\n".join(t for _, t in prosa)
    for sigla in dict.fromkeys(SIGLA.findall(entero)):
        explicada = re.search(rf"\({sigla}\)|(?<!\w){sigla}\s*\(", entero)
        if sigla not in conocidas and not explicada and not re.fullmatch("[IVXLC]+", sigla):
            b, t = next((b, t) for b, t in prosa if re.search(rf"(?<!\w){sigla}(?!\w)", t))
            anotar("aviso", "siglas", b, t, t.find(sigla), sigla, "desarróllala la primera vez, si el lector no la conoce")
    media = sum(largos) / len(largos) if largos else 0
    if len(largos) >= 5 and media > MEDIA_PALABRAS_ORACION:
        hallazgos.append({"nivel": "aviso", "regla": "media de palabras", "linea": 1, "extracto": f"{media:.1f}".replace(".", ","),
                          "consejo": f"baja la media a {MEDIA_PALABRAS_ORACION} palabras por oración"})
    if len(palabras_prosa) > PALABRAS_CON_INDICE and not any(t == "título" and b.strip().lower() in ("contenido", "índice") for t, _, b in lista):
        hallazgos.append({"nivel": "aviso", "regla": "índice", "linea": 1, "extracto": f"{len(palabras_prosa)} palabras",
                          "consejo": f"a partir de {PALABRAS_CON_INDICE} palabras, añade «## Contenido» con enlaces a los apartados"})
    inflesz = None
    if palabras_prosa and largos:
        inflesz = round(206.835 - 62.3 * sum(map(silabas, palabras_prosa)) / len(palabras_prosa) - media, 1)
    hallazgos.sort(key=lambda h: (h["linea"], h["nivel"] != "error"))
    return {
        "metricas": {"palabras": len(palabras_prosa), "oraciones": len(largos), "media": round(media, 1),
                     "maxima": max(largos, default=0), "inflesz": inflesz,
                     "errores": sum(h["nivel"] == "error" for h in hallazgos),
                     "avisos": sum(h["nivel"] == "aviso" for h in hallazgos)},
        "hallazgos": hallazgos,
    }


def main():
    for flujo in (sys.stdout, sys.stderr):
        flujo.reconfigure(encoding="utf-8")
    args = argparse.ArgumentParser(description="Revisa un texto en español según la skill lenguaje-claro.")
    args.add_argument("archivo", help="archivo de texto o Markdown, o - para la entrada estándar")
    args.add_argument("--json", action="store_true", help="salida en JSON")
    opciones = args.parse_args()
    try:
        datos = sys.stdin.buffer.read() if opciones.archivo == "-" else Path(opciones.archivo).read_bytes()
        texto = datos.decode("utf-8-sig")
    except (OSError, UnicodeDecodeError) as fallo:
        print(f"No puedo leer {opciones.archivo}: {fallo}", file=sys.stderr)
        return 2
    informe = revisar(texto)
    if opciones.json:
        print(json.dumps(informe, ensure_ascii=False, indent=2))
    else:
        for h in informe["hallazgos"]:
            print(f"{h['linea']:>4}  {h['nivel']:<5}  {h['regla']}: {h['extracto']}  ->  {h['consejo']}")
        m = informe["metricas"]
        for clave in ("media", "inflesz"):
            m[clave] = str(m[clave]).replace(".", ",")
        print(f"\n{m['errores']} errores, {m['avisos']} avisos. {m['palabras']} palabras, {m['oraciones']} oraciones, "
              f"media {m['media']}, máxima {m['maxima']}. Legibilidad INFLESZ: {m['inflesz']} (55 o más: normal).")
    return 1 if informe["metricas"]["errores"] else 0


if __name__ == "__main__":
    sys.exit(main())
