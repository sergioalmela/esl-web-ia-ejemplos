import subprocess
import sys
import unittest
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
SALIDA = "Comida: 14.60\nLibros: 8.00\nTransporte: 3.40\nTotal: 26.00\n"


class GastosTest(unittest.TestCase):
    def ejecutar(self, archivo):
        return subprocess.run(
            [sys.executable, str(BASE / "gastos.py"), str(BASE / "datos" / archivo)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_decimales_con_punto(self):
        resultado = self.ejecutar("gastos.csv")
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stdout, SALIDA)

    def test_decimales_con_coma(self):
        resultado = self.ejecutar("gastos-coma.csv")
        self.assertEqual(resultado.returncode, 0)
        self.assertEqual(resultado.stdout, SALIDA)

    def test_importe_invalido_no_publica_un_total_parcial(self):
        resultado = self.ejecutar("importe-incorrecto.csv")
        self.assertEqual(resultado.returncode, 1)
        self.assertEqual(resultado.stdout, "")
        self.assertIn("línea 3: importe no válido", resultado.stderr)


if __name__ == "__main__":
    unittest.main()
