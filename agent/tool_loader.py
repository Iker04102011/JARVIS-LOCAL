"""
Tool Loader - Conector Universal Dinámico
Carga automáticamente todas las funciones de la carpeta actions/
"""

import importlib
import inspect
import os
from pathlib import Path
from typing import Dict, Callable, Any


class ToolLoader:
    def __init__(self, actions_path: str = "actions"):
        self.actions_path = Path(actions_path)
        self.tools: Dict[str, Callable] = {}
        self.tool_schemas: list = []
        self._load_all_tools()

    def _load_all_tools(self):
        """Escanea y carga todas las funciones de actions/"""
        if not self.actions_path.exists():
            print("[ToolLoader] Carpeta actions/ no encontrada.")
            return

        for file in self.actions_path.glob("*.py"):
            if file.name.startswith("_"):
                continue

            module_name = file.stem
            try:
                module = importlib.import_module(f"actions.{module_name}")
                self._register_functions(module, module_name)
            except Exception as e:
                print(f"[ToolLoader] Error cargando {module_name}: {e}")

    def _register_functions(self, module, module_name: str):
        """Registra todas las funciones públicas del módulo"""
        for name, func in inspect.getmembers(module, inspect.isfunction):
            if name.startswith("_"):
                continue

            full_name = f"{module_name}_{name}"
            self.tools[full_name] = func

            # Crear schema simple para la IA
            schema = self._create_schema(full_name, func)
            self.tool_schemas.append(schema)

    def _create_schema(self, name: str, func: Callable) -> Dict:
        """Crea un schema básico de herramienta"""
        sig = inspect.signature(func)
        properties = {}
        required = []

        for param_name, param in sig.parameters.items():
            if param_name == "self":
                continue
            properties[param_name] = {"type": "string"}
            if param.default == inspect.Parameter.empty:
                required.append(param_name)

        return {
            "type": "function",
            "function": {
                "name": name,
                "description": func.__doc__ or f"Ejecuta {name}",
                "parameters": {
                    "type": "object",
                    "properties": properties,
                    "required": required
                }
            }
        }

    def get_available_tools(self) -> list:
        return self.tool_schemas

    def execute(self, tool_name: str, arguments: Dict) -> Any:
        """Ejecuta una herramienta por nombre"""
        if tool_name not in self.tools:
            return f"Error: Herramienta '{tool_name}' no encontrada."

        try:
            return self.tools[tool_name](**arguments)
        except Exception as e:
            return f"Error ejecutando {tool_name}: {e}"


# Instancia global
tool_loader = ToolLoader()