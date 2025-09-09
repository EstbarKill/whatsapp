@echo off
echo ========================================
echo  Instalacion Alternativa
echo ========================================
echo.

REM Verificar Python
python --version
if errorlevel 1 (
    echo Python no encontrado. Instalando desde Microsoft Store...
    start ms-windows-store://pdp/?productid=9NRWMJP3717K
    echo.
    echo Despues de instalar Python desde Microsoft Store:
    echo 1. Reinicie esta ventana de comandos
    echo 2. Ejecute este script nuevamente
    pause
    exit /b 1
)

echo Instalando con pip sin cache...
python -m pip install --no-cache-dir --upgrade pip
python -m pip install --no-cache-dir PyQt6
python -m pip install --no-cache-dir pyinstaller

echo.
echo Verificando instalacion...
python -c "import PyQt6.QtWidgets; print('PyQt6 OK')"
python -c "import PyInstaller; print('PyInstaller OK')"

echo.
echo Instalacion alternativa completada.
pause
