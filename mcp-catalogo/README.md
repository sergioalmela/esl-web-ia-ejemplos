# Catálogo de libros mediante MCP

Ejemplo local de ElSoftwareLibre para Codex CLI y Claude Code. Expone una única herramienta de lectura, `consultar_libro`. El catálogo es ficticio y se abre desde la misma carpeta que el script.

Desde esta carpeta y con Python 3.11 o posterior:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
codex mcp add catalogo -- "$PWD/.venv/bin/python" "$PWD/servidor.py"
claude mcp add --transport stdio --scope local catalogo -- "$PWD/.venv/bin/python" "$PWD/servidor.py"
```

Los comandos de registro son independientes. Ejecuta el del cliente con el que vayas a hacer la prueba. En el chat, pide consultar «Linux en casa» con la herramienta `consultar_libro`. Cambia su disponibilidad en `catalogo.json`, guarda y pide una nueva consulta. Prueba también un título inexistente. En `evidencia.txt` puedes ver los resultados extraídos de las llamadas reales con ambos clientes.

Para retirarlo, usa `codex mcp remove catalogo` o `claude mcp remove --scope local catalogo`. En Claude Code, hazlo desde esta carpeta.
