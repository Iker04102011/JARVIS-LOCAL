"""
JARVIS Local - Versión corregida
"""

import sys
from pathlib import Path
import json

sys.path.append(str(Path(__file__).parent))

from core.local_llm_client import LocalLLMClient
from agent.tool_loader import tool_loader


class JarvisLocal:
    def __init__(self):
        self.client = LocalLLMClient(
            base_url="http://localhost:8080/v1",
            model="qwen2.5-1.5b"
        )

        if not self.client.is_available():
            print("[ERROR] No se detecta llama-server")
            sys.exit(1)

        self.tools = tool_loader.get_available_tools()
        print(f"[JARVIS] Herramientas disponibles: {len(self.tools)}")

    def run(self):
        print("\n=== JARVIS Local (Qwen2.5 1.5B) ===\n")

        while True:
            try:
                user_input = input("Tú: ").strip()
                if user_input.lower() in ["salir", "exit", "quit"]:
                    break
                if not user_input:
                    continue

                messages = [
                    {"role": "system", "content": "Eres JARVIS, un asistente local eficiente."},
                    {"role": "user", "content": user_input}
                ]

                response = self.client.chat(messages, tools=self.tools if self.tools else None)
                msg = response["choices"][0]["message"]

                # === CORRECCIÓN AQUÍ ===
                tool_calls = msg.get("tool_calls")
                if tool_calls:
                    for tc in tool_calls:
                        name = tc["function"]["name"]
                        args = json.loads(tc["function"]["arguments"] or "{}")
                        result = tool_loader.execute(name, args)
                        print(f"[Acción] {name} → {result}")
                else:
                    content = msg.get("content", "")
                    print(f"Jarvis: {content}\n")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"[Error] {e}\n")

        print("\nJARVIS cerrado.")


if __name__ == "__main__":
    JarvisLocal().run()