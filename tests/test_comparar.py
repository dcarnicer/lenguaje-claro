"""Pruebas del cotejo. Uso: python tests/test_comparar.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUIONES = Path(__file__).resolve().parent.parent / "skills/lenguaje-claro/scripts"
sys.path.insert(0, str(GUIONES))
from comparar import comparar  # noqa: E402


def halla(original, nuevo, nivel=None):
    return [h["regla"] for h in comparar(original, nuevo) if nivel in (None, h["nivel"])]


class Datos(unittest.TestCase):
    def test_mismo_dato_escrito_de_otra_forma(self):
        for original, nuevo in (
            ("Cuesta 14500€ al año.", "Cuesta 14 500 € al año."),
            ("Cuesta 14.500 euros.", "Cuesta 14 500 €."),
            ("Sube un 3.5%.", "Sube un 3,5 %."),
            ("Hasta dos jornadas semanales.", "Hasta 2 días por semana."),
            ("Hay 4 caídas.", "Hay cuatro caídas."),
            ("Personas de sesenta y cinco años.", "Personas de 65 años."),
            ("Corte de 02:00 a 06:00.", "Corte de 2:00 a 6:00."),
            ("Abre de 9 a 14 horas.", "Abre de 9:00 a 14:00."),
            ("La reunión es a las 10h.", "La reunión es a las 10:00."),
            ("Con 9h de caída.", "Con 9 horas de caída."),
            ("Vence el 05/03/2026.", "Vence el 5 de marzo de 2026."),
            ("Reunión 9 sept 2026.", "Reunión del 9 de septiembre de 2026."),
            ("Pasa del 1 al 22 de octubre.", "Pasa del 1 de octubre al 22 de octubre."),
            ("Soporte 24x7.", "Soporte las 24 horas, todos los días."),
            ("Llama al 900 123 456.", "Llama al 900123456."),
            ("Mira https://ejemplo.es/a.", "Mira [la guía](https://ejemplo.es/a)."),
            ("Tiene un coste.", "Tiene coste."),
        ):
            self.assertEqual(halla(original, nuevo), [], original)

    def test_dato_perdido(self):
        for original, nuevo, regla in (
            ("Asistieron 2000 personas.", "Asistieron muchas personas.", "número perdido"),
            ("Vence el 5 de marzo.", "Vence pronto.", "fecha perdida"),
            ("Vence el 5 de marzo.", "Vence el 6 de marzo.", "fecha perdida"),
            ("Cierra a las 14:30.", "Cierra a mediodía.", "hora perdida"),
            ("Artículo 14. Cierra a las 14:00.", "Cierra a las 14:00.", "número perdido"),
            ("Escribe a ayuda@ejemplo.es.", "Escribe a soporte.", "literal perdido"),
            ("Ejecuta `npm install`.", "Instala el paquete.", "literal perdido"),
            ("Consulta el expediente AB-1234.", "Consulta el expediente.", "código perdido"),
        ):
            self.assertIn(regla, halla(original, nuevo, "error"), original)

    def test_dato_nuevo_es_aviso(self):
        self.assertEqual(halla("Alfa cuesta 10 € y Beta, 7 €.", "Alfa cuesta 10 € y Beta, 7 €: 3 € menos.", "aviso"), ["número nuevo"])

    def test_los_numeros_de_la_lista_no_cuentan(self):
        self.assertEqual(halla("Abre la caja. Saca el cable.", "1. Abre la caja.\n2. Saca el cable."), [])


class Matices(unittest.TestCase):
    def test_matiz_perdido(self):
        for original, nuevo, regla in (
            ("Puede que falle.", "Falla.", "duda perdida"),
            ("A lo mejor tarda más.", "Tarda más.", "duda perdida"),
            ("Se permite, salvo en agosto.", "Se permite.", "excepción perdida"),
            ("Hasta 5 días.", "Son 5 días.", "límite perdido"),
            ("Debe firmar el contrato.", "Firma del contrato.", "obligación perdida"),
            ("No abras la caja.", "Abre la caja.", "negación perdida"),
        ):
            self.assertIn(regla, halla(original, nuevo, "aviso"), original)

    def test_matiz_conservado(self):
        self.assertEqual(halla("Se permite, salvo en agosto.", "Se permite, excepto en agosto."), [])


class Programa(unittest.TestCase):
    def test_condicion_sin_localizar(self):
        original = "Puedes pedir la devolución solo si presentas el recibo. La tienda abre los sábados, salvo en agosto."
        self.assertIn("condición sin localizar", halla(original, "Puedes pedir la devolución en la tienda. La tienda abre los sábados, salvo en agosto."))
        self.assertNotIn("condición sin localizar", halla(original, "Si presentas el recibo, puedes pedir la devolución. La tienda abre los sábados, excepto en agosto."))

    def test_duda_sin_localizar(self):
        original = "El tiempo estimado de copia del archivo es de unas 3 horas. No se sabe si cabe en el disco."
        self.assertIn("duda sin localizar", halla(original, "Copiar el archivo lleva unas 3 horas. No sabemos si cabe en el disco."))
        self.assertNotIn("duda sin localizar", halla(original, "Se estima que copiar el archivo lleva unas 3 horas de tiempo. No sabemos si cabe en el disco."))

    def test_codigos_de_salida(self):
        with tempfile.TemporaryDirectory() as carpeta:
            a, b, c = (Path(carpeta) / n for n in ("a.md", "b.md", "c.md"))
            a.write_text("Cuesta 40 €.", encoding="utf-8")
            b.write_text("El coste es de 40 €.", encoding="utf-8")
            c.write_text("Cuesta poco.", encoding="utf-8")
            salida = lambda *r: subprocess.run([sys.executable, str(GUIONES / "comparar.py"), *map(str, r)], capture_output=True).returncode
            self.assertEqual([salida(a, b), salida(a, c), salida(a, Path(carpeta) / "no.md")], [0, 1, 2])


    def test_los_avisos_del_final_no_cuentan(self):
        original = "Llama el 5 de marzo. Hubo 37 ofertas."
        self.assertEqual([h["dato"] for h in comparar(original, "Llama el 5 de marzo.\n\n---\nPuede sobrar: las 37 ofertas.") if h["nivel"] == "error"], ["37"])
        self.assertEqual([h for h in comparar(original, "Llama el 5 de marzo.\n\n---\n\nHubo 37 ofertas.") if h["nivel"] == "error"], [])


if __name__ == "__main__":
    unittest.main()
