# JARVIS Local - Qwen2.5 1.5B + llama.cpp (Vulkan)

## Requisitos
- Python 3.10+
- llama-server.exe (compilado con Vulkan)
- Modelo: qwen2.5-1.5b-instruct (GGUF Q4_K_M recomendado)

## Cómo usar

1. Coloca este ZIP en la raíz de tu proyecto JARVIS.
2. Extrae los archivos nuevos.
3. Coloca `llama-server.exe` y tu modelo en la carpeta `models/`.
4. Ejecuta `start_jarvis.bat`.

El script se encargará de:
- Iniciar llama-server automáticamente si no está corriendo.
- Cargar JARVIS con el modelo local.
- Usar las herramientas de la carpeta `actions/` automáticamente.

## Archivos clave
- `main_local.py` → Ejecuta JARVIS
- `start_jarvis.bat` → Inicia todo
- `core/local_llm_client.py` → Comunicación con llama.cpp
- `agent/tool_loader.py` → Carga dinámica de herramientas

## Notas
- Usa solo CPU + Vulkan según tu RX 550.
- Modelo pequeño (1.5B) para mayor estabilidad.