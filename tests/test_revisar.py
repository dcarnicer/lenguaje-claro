"""Pruebas del revisor. Ejecuta: python tests/test_revisar.py"""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "skills/lenguaje-claro/scripts"))
from revisar import bloques, cargar_lista, cargar_vocabulario, oraciones, revisar, silabas


def reglas(texto, nivel=None):
    return [h["regla"] for h in revisar(texto)["hallazgos"] if nivel in (None, h["nivel"])]


class Revisor(unittest.TestCase):
    def test_texto_claro_no_da_hallazgos(self):
        self.assertEqual(reglas("He corregido el error de acceso. Ya puedes iniciar sesión con tu cuenta."), [])

    def test_carga_todas_las_secciones(self):
        self.assertEqual(len({r[0] for r in cargar_vocabulario()}), 8)

    def test_formas_flexionadas_y_comodines(self):
        self.assertIn("burocratismos", reglas("El equipo llevó a cabo el cambio."))
        self.assertIn("burocratismos", reglas("Se procedió a reiniciarlo."))
        self.assertIn("muletillas", reglas("No solo es rápido, sino también barato."))

    def test_no_marca_palabras_que_contienen_otra(self):
        self.assertEqual(reglas("El soporte técnico está en la aplicación. El comité está abierto."), [])

    def test_ignora_codigo_citas_y_menciones(self):
        self.assertEqual(reglas("```\nsólo deploy\n```\n\n> sólo deploy\n\nUsa `deploy --all`. No escribas «sólo»."), [])

    def test_linea_correcta(self):
        h = revisar("# Título\n\nPrimera línea\ncon sólo dos.\n")["hallazgos"]
        self.assertEqual([(x["regla"], x["linea"]) for x in h], [("ortografía", 4)])

    def test_abreviaturas_y_decimales_no_cortan(self):
        self.assertEqual(len(oraciones("El Sr. López pagó 3.5 veces más, p. ej. en Madrid. Fin.")), 2)

    def test_unidad_al_final_corta_la_oracion(self):
        self.assertEqual(len(oraciones("Tarda 30 s. El servidor responde.")), 2)
        self.assertEqual(len(oraciones("Lo firma D. Juan Ruiz, de Alfa S. A. Madrid, p. 35.")), 1)

    def test_tiempo_horas_y_plural(self):
        self.assertIn("unidades", reglas("Tarda 41 s en total.", "error"))
        self.assertIn("horas", reglas("Abre a las 09:00.", "error"))
        self.assertIn("tratamiento", reglas("No podréis entrar.", "aviso"))
        self.assertEqual(reglas("Hay seis cajas y un país. Abre a las 10:00."), [])

    def test_nombres_protegidos_y_fin(self):
        self.assertEqual(reglas("Usamos Life Sciences Cloud con una Connected App."), [])
        self.assertIn("anglicismos y calcos", reglas("Lo subimos al cloud."))
        self.assertEqual(reglas("Parten del mismo equipo."), [])
        self.assertIn("burocratismos", reglas("El plazo y la ampliación del mismo."))

    def test_asumir_solo_como_suponer(self):
        self.assertEqual(reglas("Atención al cliente no puede asumir las llamadas."), [])
        self.assertIn("anglicismos y calcos", reglas("Asumimos que el banco contestará."))

    def test_dicho_como_verbo(self):
        self.assertEqual(reglas("El ayuntamiento ha dicho que no."), [])
        self.assertIn("burocratismos", reglas("Se revisará dicho contrato."))

    def test_letra_de_opcion_no_es_abreviatura(self):
        self.assertEqual(len(oraciones("Recomiendo la opción B. Es más barata.")), 2)
        self.assertEqual(len(oraciones("Baja por la escalera B. Si vives en la A. No hagas nada.")), 3)
        self.assertEqual(len(oraciones("Lo firma J. Pérez. Después, sigue.")), 2)

    def test_sinonimos_mezclados(self):
        self.assertIn("sinónimos", reglas("Comprueba la clave.\n\nVerifica el correo.", "aviso"))
        self.assertEqual(reglas("Comprueba la clave.\n\nComprueba el correo."), [])

    def test_cinco_cifras_sin_espacio(self):
        self.assertIn("millares", reglas("Cuesta 10140 € al año."))
        self.assertNotIn("millares", reglas("Cuesta 10 140 € al año y 2340 € más por el 28001 de Madrid."))

    def test_distinto_de_no_es_exclamacion(self):
        self.assertEqual(reglas("Se borran los registros con Status != New."), [])
        self.assertIn("signos de apertura", reglas("Funciona!"))

    def test_cuatro_cifras_sin_espacio(self):
        self.assertIn("millares", reglas("Cuesta 9 200 € al año.", "aviso"))
        for correcto in ("Cuesta 9200 € al año.", "Cuesta 12 500 € al año.", "Son 1 234 567 personas.", "Llama al 900 000 111."):
            self.assertEqual(reglas(correcto), [])

    def test_siglas_sin_explicar(self):
        self.assertIn("siglas", reglas("Pide la TSE en la web.", "aviso"))
        self.assertEqual(reglas("Pide la tarjeta sanitaria europea (TSE). La TSE es gratis. Ocupa 5 MB en PDF."), [])

    def test_las_siglas_conocidas_coinciden_con_la_skill(self):
        skill = (Path(__file__).parents[1] / "skills/lenguaje-claro/SKILL.md").read_text(encoding="utf-8")
        fila = next(l for l in skill.splitlines() if l.startswith("| Siglas que no se desarrollan"))
        self.assertEqual(set(re.findall(r"\b[A-Z]{2,}\b", fila)), {s for g in cargar_lista("Siglas conocidas") for s in g})

    def test_imagen_no_es_exclamacion(self):
        self.assertEqual(reglas("![Pruebas](https://ejemplo.es/a.svg) [![Licencia](b.svg)](LICENSE)"), [])
        self.assertIn("signos de apertura", reglas("Ya funciona!"))

    def test_imagen_sin_texto_alternativo(self):
        self.assertEqual(reglas("Mira la pantalla:\n\n![](captura.png)", "error"), ["imágenes"])
        self.assertEqual(reglas("Mira la pantalla:\n\n![Botón Exportar, arriba a la derecha](captura.png)"), [])
        self.assertEqual(reglas("Escribe `![](captura.png)` en el archivo."), [])

    def test_indice_en_textos_largos(self):
        largo = "Esto es una oración breve de prueba.\n\n" * 300
        self.assertIn("índice", reglas(largo, "aviso"))
        self.assertNotIn("índice", reglas("## Contenido\n\n" + largo, "aviso"))
        self.assertNotIn("índice", reglas("Esto es una oración breve de prueba.", "aviso"))

    def test_formulas_de_malas_noticias(self):
        self.assertEqual(reglas("Lamentamos comunicarle que no hay plazas.", "error"), ["burocratismos"])
        self.assertEqual(reglas("Lamentamos el retraso.", "error"), [])

    def test_longitudes(self):
        self.assertIn("oración larga", reglas("palabra " * 31 + "."))
        self.assertNotIn("oración larga", reglas("palabra " * 30 + "."))
        self.assertIn("párrafo largo", reglas("Esto es breve. " * 6))

    def test_tipografia(self):
        for texto, regla in (('Dijo "hola" a todos.', "comillas"), ("Sube un 25% hoy.", "porcentaje"),
                             ("Las APIs fallan.", "plural de siglas"), ("El plan —el nuevo— va bien.", "raya"),
                             ("Vamos? Sí.", "signos de apertura"), ("Cuesta 3.5 € más.", "decimales"),
                             ("Pesa 50MB.", "unidades")):
            self.assertIn(regla, reglas(texto, "error"), texto)

    def test_versiones_no_son_decimales(self):
        self.assertEqual(reglas("Instala la versión 3.12 de Python."), [])

    def test_mezcla_de_tratamiento(self):
        self.assertIn("tratamiento", reglas("Revisa tu solicitud.\n\nUsted recibirá una carta."))

    def test_gerundio_y_pasiva_son_avisos(self):
        self.assertEqual(reglas("Cambia el índice, permitiendo búsquedas.", "aviso"), ["gerundio"])
        self.assertEqual(reglas("El informe fue enviado ayer.", "aviso"), ["pasiva"])
        self.assertEqual(reglas("Avisa, cuando acabes, al equipo."), [])

    def test_bloques(self):
        self.assertEqual([b[0] for b in bloques("---\na: b\n---\n# T\n\nUno\ndos\n\n- x\n- y\n\n| a | b |\n|---|---|\n")],
                         ["título", "párrafo", "elemento", "elemento", "tabla"])

    def test_silabas(self):
        for palabra, n in (("sol", 1), ("ciudad", 2), ("país", 2), ("poeta", 3), ("queso", 2), ("rey", 1), ("día", 2)):
            self.assertEqual(silabas(palabra), n, palabra)


if __name__ == "__main__":
    unittest.main()
