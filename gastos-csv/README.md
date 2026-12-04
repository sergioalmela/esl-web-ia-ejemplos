# Resumir gastos desde un CSV con Python

Ejemplo de ElSoftwareLibre para practicar cómo se prepara un encargo, se detecta un fallo y se comprueba la corrección. Requiere Python 3 y su biblioteca estándar. Los tres archivos de datos son ficticios.

Desde esta carpeta:

```bash
python3 gastos.py datos/gastos.csv
python3 gastos.py datos/gastos-coma.csv
python3 -m unittest discover -s tests -v
```

Ambas ejecuciones imprimen un total de 26.00. Para ver el fallo original, ejecuta `python3 ejercicio/gastos_punto.py datos/gastos-coma.csv`. Para comprobar que la versión corregida rechaza importes con texto, ejecuta `python3 gastos.py datos/importe-incorrecto.csv`.

La cabecera es `categoria;importe`. Se admite UTF-8 con o sin BOM. El importe tiene hasta doce cifras enteras y dos decimales opcionales, con punto o coma. Quedan fuera los símbolos de moneda, los miles agrupados, los reembolsos y la conversión de divisas. Esta es una herramienta didáctica para un formato definido.
