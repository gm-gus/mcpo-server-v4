from fastmcp import FastMCP
from pydantic import BaseModel, Field

# IMPORTANTE: Importamos la función de tu archivo base
from tools.word_tool import create_word


class Word(BaseModel):
    """Modelo para validar el documento Word generado."""

    title: str = Field(..., description="Título del documento")
    content: str = Field(..., description="Contenido del documento")
    filepath: str = Field(..., description="Ruta local del archivo .docx generado")
    url_descarga: str = Field(
        ..., description="URL para descargar el archivo desde el servidor"
    )


mcp = FastMCP("mcp-server-demo")


@mcp.tool()
def word_doc(title: str, content: str) -> str:
    """
    Genera un documento de Microsoft Word (.docx).

    **Parámetros:**
    - title: Título del documento
    - content: Contenido del documento
    """
    # Ejecuta la lógica de la herramienta que arreglamos antes
    filepath = create_word(title, content)

    return f"✅ Documento creado con éxito. Ruta: {filepath}"


if __name__ == "__main__":
    # Iniciar servidor MCP sobre stdio
    mcp.run(transport="stdio", port=8000)
