@echo off
echo ========================================
echo  WhatsApp Llamadas - Instalador
echo ========================================
echo.

REM Verificar si Python está instalado
echo Verificando instalacion de Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH
    echo.
    echo Por favor:
    echo 1. Descargue Python desde https://python.org
    echo 2. Durante la instalacion, marque "Add Python to PATH"
    echo 3. Reinicie el sistema despues de la instalacion
    echo.
    pause
    exit /b 1
)

python --version
echo Python encontrado correctamente.
echo.

REM Actualizar pip primero
echo Actualizando pip...
python -m pip install --upgrade pip
echo.

REM Instalar dependencias una por una para mejor control de errores
echo Instalando PyQt6...
python -m pip install PyQt6
if errorlevel 1 (
    echo ERROR: No se pudo instalar PyQt6
    echo Intentando con version especifica...
    python -m pip install PyQt6==6.4.0
    if errorlevel 1 (
        echo ERROR: Fallo la instalacion de PyQt6
        echo Verifique su conexion a internet y vuelva a intentar
        pause
        exit /b 1
    )
)
echo PyQt6 instalado correctamente.
echo.

echo Instalando PyInstaller...
python -m pip install pyinstaller
if errorlevel 1 (
    echo ERROR: No se pudo instalar PyInstaller
    echo Intentando con version especifica...
    python -m pip install pyinstaller==5.13.2
    if errorlevel 1 (
        echo ERROR: Fallo la instalacion de PyInstaller
        pause
        exit /b 1
    )
)
echo PyInstaller instalado correctamente.
echo.

REM Verificar instalaciones
echo Verificando instalaciones...
python -c "import PyQt6; print('PyQt6: OK')" 2>nul
if errorlevel 1 (
    echo ADVERTENCIA: PyQt6 no se importa correctamente
)

python -c "import PyInstaller; print('PyInstaller: OK')" 2>nul
if errorlevel 1 (
    echo ADVERTENCIA: PyInstaller no se importa correctamente
)

echo.
echo ========================================
echo  INSTALACION COMPLETADA
echo ========================================
echo.
echo Las dependencias se han instalado correctamente.
echo Ahora puede ejecutar build_exe.bat para crear el archivo .exe
echo.
pause
