from docx import Document
import pathlib
import uuid


def create_word(title: str, content: str):
    """Crea un documento Word con título y contenido."""
    # 1. Definimos la carpeta de destino
    docs_dir = pathlib.Path(__file__).parent.parent.parent / "files"

    # 2. CRÍTICO: Crea la carpeta si no existe para evitar FileNotFoundError
    docs_dir.mkdir(parents=True, exist_ok=True)

    uuid_str = str(uuid.uuid4())[:8]
    document = Document()
    document.add_heading(title, 0)
    document.add_paragraph(content)
    filepath = docs_dir / f"demo_{uuid_str}.docx"
    document.save(filepath)
    # url = f"http://localhost:8000/files/{filepath.name}"
    # 3. Retornamos la ruta absoluta como string para que el cliente MCP la localice sin errores
    return str(filepath)


if __name__ == "__main__":
    # Test rápido
    try:
        result = create_word("Esto es el título", "A plain paragraph having some")
        print(f"✅ Documento creado en: {result}")
    except Exception as e:
        print(f"❌ Error: {e}")
