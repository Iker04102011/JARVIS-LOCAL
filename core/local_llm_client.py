"""
Local LLM Client - Optimizado para llama.cpp server (Vulkan)
Compatible con Qwen2.5 1.5B y modelos pequeños
"""

import requests
import json
from typing import List, Dict, Any, Optional


class LocalLLMClient:
    """
    Cliente eficiente para llama.cpp server.
    Usa el endpoint /v1/chat/completions (compatible OpenAI).
    """

    def __init__(self, base_url: str = "http://localhost:8080/v1", model: str = "qwen2.5-1.5b"):
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.session = requests.Session()
        self.timeout = 180

    def chat(self, messages: List[Dict], tools: Optional[List[Dict]] = None) -> Dict:
        """
        Envía mensajes al modelo local.
        """
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.3,
            "top_p": 0.9,
            "stream": False,
        }

        if tools:
            payload["tools"] = tools
            payload["tool_choice"] = "auto"

        try:
            response = self.session.post(
                f"{self.base_url}/chat/completions",
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Error conectando con llama-server: {e}")

    def is_available(self) -> bool:
        """Verifica si el servidor está activo"""
        try:
            resp = self.session.get(f"{self.base_url}/models", timeout=5)
            return resp.status_code == 200
        except:
            return False

    def get_model_info(self) -> str:
        try:
            resp = self.session.get(f"{self.base_url}/models", timeout=5)
            if resp.status_code == 200:
                data = resp.json()
                return data.get("data", [{}])[0].get("id", "unknown")
        except:
            pass
        return "unknown"