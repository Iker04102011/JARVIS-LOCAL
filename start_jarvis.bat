@echo off
title JARVIS Local - Qwen2.5 1.5B (Vulkan)

echo =================================================
echo   JARVIS - Modo Local (llama.cpp Vulkan)
echo =================================================
echo.

set LLAMA_PATH=C:\Users\Iker\Downloads\JARVIS_Adaptado_LLAMA\llama-b4610-bin-win-vulkan-x64
set MODEL_PATH=C:\Users\Iker\Downloads\JARVIS_Adaptado_LLAMA\models\qwen2.5-1.5b-instruct-q4_k_m.gguf

:: Verificar si llama-server ya está corriendo
curl -s http://localhost:8080/v1/models >nul 2>&1
if %errorlevel% equ 0 (
    echo [OK] Servidor llama.cpp ya está activo.
    goto :start_jarvis
)

echo [INFO] Iniciando llama-server...
cd /d "%LLAMA_PATH%"

start /B "" "llama-server.exe" -m "%MODEL_PATH%" --port 8080 -ngl 30 --host 0.0.0.0

timeout /t 10 >nul

curl -s http://localhost:8080/v1/models >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] No se pudo iniciar el servidor.
    pause
    exit /b
)

echo [OK] Servidor iniciado correctamente.
echo.

:start_jarvis
echo [INFO] Iniciando JARVIS...
cd /d "C:\Users\Iker\Downloads\JARVIS_Adaptado_LLAMA"
python main_local.py

echo.
echo JARVIS cerrado.
pause