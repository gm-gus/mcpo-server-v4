import asyncio
from dotenv import load_dotenv
from fastmcp import Client
import ollama
import os

load_dotenv()
model_name = os.getenv("MODEL")

mcp_url = os.getenv("MCP_URL")


async def main():
    print("Iniciando Agente...")
    client = Client(mcp_url)

    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Use the provided tools if necessary.",
        }
    ]

    async with client:
        print("✅ ¡Conectado al servidor MCP!")

        # --- 1. TU CÓDIGO PARA OBTENER Y FORMATEAR HERRAMIENTAS ---
        tools = await client.list_tools()
        ollama_tools = []

        print("\n🛠️  Herramientas disponibles:")
        for tool in tools:
            print(f"Tool: {tool.name} - {tool.description}")
            if hasattr(tool, "meta") and tool.meta:
                fastmcp_meta = tool.meta.get("_fastmcp", {})
                print(f"Tags: {fastmcp_meta.get('tags', [])}")

            # Formato requerido por Ollama
            ollama_tools.append(
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema or {},
                    },
                }
            )
            print("-" * 30)

        print("\n🤖 Agente listo. Escribe 'salir' para terminar.\n")

        # --- 2. EL BUCLE DEL AGENTE ---
        while True:
            # Usamos to_thread también para el input para no bloquear el bucle de eventos
            user_input = await asyncio.to_thread(input, "Tú: ")

            if user_input.lower() in ["salir", "exit", "quit"]:
                break
            if not user_input.strip():
                continue

            messages.append({"role": "user", "content": user_input})

            # ALTERNATIVA 1: Llamamos a ollama.chat usando asyncio.to_thread
            response = await asyncio.to_thread(
                ollama.chat, model=model_name, messages=messages, tools=ollama_tools
            )

            # Guardamos la respuesta en el historial
            messages.append(response.message)

            # --- 3. EJECUCIÓN DE HERRAMIENTAS ---
            if response.message.tool_calls:
                for tool_call in response.message.tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = tool_call.function.arguments

                    print(
                        f"\n   [⚙️ Ejecutando: {tool_name} con parámetros {tool_args}]"
                    )

                    try:
                        # Ejecutamos la herramienta en el servidor MCP
                        # await client.call_tool() es el método estándar en fastmcp/mcp
                        tool_result = await client.call_tool(tool_name, tool_args)

                        # Extraemos el texto de la respuesta del MCP
                        if isinstance(tool_result, list):
                            result_text = "\n".join(
                                [c.text for c in tool_result if hasattr(c, "text")]
                            )
                        else:
                            result_text = str(tool_result)

                        print(f"   [✅ Resultado: {result_text}]\n")

                    except Exception as e:
                        result_text = f"Error al ejecutar la herramienta: {str(e)}"
                        print(f"   [❌ {result_text}]\n")

                    # Añadimos el resultado al historial con el rol "tool"
                    messages.append(
                        {"role": "tool", "content": result_text, "name": tool_name}
                    )

                # Segunda llamada a Ollama (también con to_thread) para que genere
                # la respuesta final usando la información que le dio la herramienta
                final_response = await asyncio.to_thread(
                    ollama.chat, model=model_name, messages=messages
                )

                messages.append(final_response.message)
                print(f"Bot: {final_response.message.content}\n")

            else:
                # Si no quiso usar herramientas, simplemente imprimimos su respuesta
                print(f"Bot: {response.message.content}\n")


if __name__ == "__main__":
    print(f"Usando modelo: {model_name}")
    print(f"Conectando al MCP en: {mcp_url}")
    asyncio.run(main())
