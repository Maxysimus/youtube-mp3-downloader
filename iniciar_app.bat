@echo off
setlocal
cd /d "%~dp0"

set "PYTHON=%~dp0venv\Scripts\python.exe"

if not exist "%PYTHON%" (
    where py >nul 2>nul
    if errorlevel 1 (
        where python >nul 2>nul
        if errorlevel 1 (
            echo Error: instala Python 3.9 o superior y vuelve a ejecutar este archivo.
            pause
            exit /b 1
        )
        python -m venv "%~dp0venv"
    ) else (
        py -3 -m venv "%~dp0venv"
    )
    if errorlevel 1 (
        echo Error: no se pudo crear el entorno virtual.
        pause
        exit /b 1
    )
)

"%PYTHON%" -c "import sys; raise SystemExit(0 if sys.version_info >= (3, 9) else 1)"
if errorlevel 1 (
    echo Error: se necesita Python 3.9 o superior.
    pause
    exit /b 1
)

"%PYTHON%" -c "import gradio, yt_dlp" >nul 2>nul
if errorlevel 1 (
    echo Instalando las dependencias necesarias...
    "%PYTHON%" -m pip install "gradio==5.31.0" "yt-dlp==2025.1.26"
    if errorlevel 1 (
        echo Error: no se pudieron instalar las dependencias.
        pause
        exit /b 1
    )
)

where ffmpeg >nul 2>nul
if errorlevel 1 (
    echo Aviso: FFmpeg no esta instalado o no esta en PATH.
    echo La conversion a MP3 no funcionara; puedes conservar el audio original.
)

echo Iniciando AudioFlow...
"%PYTHON%" -m src.app
if errorlevel 1 (
    echo La aplicacion termino con un error.
    pause
    exit /b 1
)

endlocal
