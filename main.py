import logging
import sys
from src.server import mcp

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    stream=sys.stderr,
)

logger = logging.getLogger(__name__)


def main():
    """Inicia el servidor MCP."""
    logger.info("🚀 Iniciando mcpo-server-v4...")
    try:
        mcp.run(transport="stdio")
    except KeyboardInterrupt:
        logger.info("⏹️ Servidor cerrado por usuario")
    except Exception as e:
        logger.error(f"Error al ejecutar el servidor: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
