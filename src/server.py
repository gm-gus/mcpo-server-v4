from fastmcp import FastMCP
from pathlib import Path
from fastapi.staticfiles import StaticFiles

# Importar herramientas
from tools.word_tool import create_word

# Crear MCP server
mcp = FastMCP("mcp-server-demo")


@mcp.tool()
def word_doc(title: str, content: str) -> str:
    """
    Genera un documento de Microsoft Word (.docx).

    **Parámetros:**
    - title: Título del documento
    - content: Contenido del documento
    """
    filepath = create_word(title, content)
    filename = Path(filepath).name
    download_url = f"http://localhost:8000/files/{filename}"
    return f"✅ Documento creado. Descarga: {download_url}"


# Crear la app HTTP
mcp_app = mcp.http_app(path="/mcp")

# Montar archivos estáticos
files_dir = Path(__file__).parent.parent / "files"
files_dir.mkdir(parents=True, exist_ok=True)
mcp_app.mount("/files", StaticFiles(directory=str(files_dir)), name="files")


if __name__ == "__main__":
    import uvicorn

    # Ejecutar con HTTP transport en puerto 8000
    uvicorn.run(mcp_app, host="127.0.0.1", port=8000)
