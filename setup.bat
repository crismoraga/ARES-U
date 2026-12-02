@echo off
rem ARES-U: instalación en un paso (Windows). Requiere Python 3.12 (https://www.python.org/downloads/).
chcp 65001 >nul
cd /d "%~dp0"
echo == Creando entorno virtual .venv con Python 3.12 ==
py -3.12 -m venv .venv || python -m venv .venv
if not exist ".venv\Scripts\python.exe" (
  echo No se pudo crear el entorno. Instala Python 3.12 y vuelve a ejecutar setup.bat
  pause & exit /b 1
)
echo == Instalando dependencias (puede tardar varios minutos: incluye PyTorch) ==
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -e ".[dev,nds]" || (echo Falló la instalación & pause & exit /b 1)
echo.
echo == Verificación ==
if "%ARES_ROM_DIR%"=="" echo (ARES_ROM_DIR no definido: se buscarán las ROMs en la carpeta que contiene este proyecto)
".venv\Scripts\python.exe" scripts\verificar.py
pause
