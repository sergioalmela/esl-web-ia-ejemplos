"""Suma los gastos de un CSV ficticio por categoría."""

import argparse
import csv
import re
from collections import defaultdict
from decimal import Decimal
from pathlib import Path


PATRON_IMPORTE = re.compile(r"[0-9]{1,12}(?:[.,][0-9]{1,2})?")


def resumir(ruta):
    totales = defaultdict(Decimal)
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        filas = csv.reader(archivo, delimiter=";", strict=True)
        if next(filas, None) != ["categoria", "importe"]:
            raise ValueError("la cabecera debe ser categoria;importe")

        for fila in filas:
            if not fila:
                continue
            if len(fila) != 2 or not fila[0].strip():
                raise ValueError(f"línea {filas.line_num}: se esperan categoría e importe")

            categoria, importe = (celda.strip() for celda in fila)
            if not PATRON_IMPORTE.fullmatch(importe):
                raise ValueError(f"línea {filas.line_num}: importe no válido: {importe!r}")

            totales[categoria] += Decimal(importe.replace(",", "."))

    return totales


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="CSV con categoria e importe")
    args = parser.parse_args()
    try:
        totales = resumir(args.archivo)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Error: {error}\n")

    for categoria, importe in sorted(totales.items()):
        print(f"{categoria}: {importe:.2f}")
    print(f"Total: {sum(totales.values(), Decimal(0)):.2f}")


if __name__ == "__main__":
    main()
