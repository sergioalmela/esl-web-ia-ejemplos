"""Catálogo ficticio de libros, accesible mediante un servidor MCP local."""

import json
from pathlib import Path
from typing import TypedDict

from mcp.server.mcpserver import MCPServer

CATALOGO = Path(__file__).with_name("catalogo.json")
mcp = MCPServer("Catálogo de libros")


class Resultado(TypedDict):
    encontrado: bool
    titulo: str
    disponible: bool | None


@mcp.tool()
def consultar_libro(titulo: str) -> Resultado:
    """Busca un título exacto y devuelve su disponibilidad en el catálogo."""
    libros = json.loads(CATALOGO.read_text(encoding="utf-8"))
    consulta = titulo.strip().casefold()
    for libro in libros:
        if libro["titulo"].casefold() == consulta:
            return {
                "encontrado": True,
                "titulo": libro["titulo"],
                "disponible": libro["disponible"],
            }
    return {"encontrado": False, "titulo": titulo.strip(), "disponible": None}


if __name__ == "__main__":
    mcp.run(transport="stdio")
