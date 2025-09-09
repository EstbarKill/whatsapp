@echo off
echo ========================================
echo  WhatsApp Llamadas Enhanced - Constructor
echo ========================================
echo.

REM Verificar dependencias
python -c "import PyQt6.QtWidgets" >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyQt6 no esta instalado
    echo Ejecute install_dependencies.bat primero
    pause
    exit /b 1
)

echo Preparando construccion...

REM Limpiar builds anteriores
if exist "build" rmdir /s /q build
if exist "dist" rmdir /s /q dist

REM Crear directorio de assets
if not exist "assets" mkdir assets

echo.
echo Construyendo ejecutable mejorado...
echo.

pyinstaller ^
    --onefile ^
    --windowed ^
    --name "WhatsApp_Llamadas_Enhanced" ^
    --distpath "dist" ^
    --workpath "build" ^
    --clean ^
    --noconfirm ^
    --optimize 2 ^
    whatsapp_calls_enhanced.py

if errorlevel 1 (
    echo ERROR: Fallo la construccion
    pause
    exit /b 1
)

echo.
echo ========================================
echo  CONSTRUCCION COMPLETADA
echo ========================================
echo.

if exist "dist\WhatsApp_Llamadas_Enhanced.exe" (
    echo Ejecutable creado: WhatsApp_Llamadas_Enhanced.exe
    echo Ubicacion: %CD%\dist\
    echo.
    start dist
) else (
    echo ERROR: Ejecutable no encontrado
)

pause
