@echo off
echo ========================================
echo  WhatsApp Llamadas - Constructor EXE
echo ========================================
echo.

REM Verificar si Python está disponible
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta disponible
    echo Ejecute install_dependencies.bat primero
    pause
    exit /b 1
)

REM Verificar si PyInstaller está instalado
python -c "import PyInstaller" >nul 2>&1
if errorlevel 1 (
    echo ERROR: PyInstaller no esta instalado
    echo Ejecute install_dependencies.bat primero
    pause
    exit /b 1
)

REM Crear directorio de assets si no existe
echo Preparando directorios...
if not exist "assets" (
    mkdir assets
    echo Directorio assets creado
)

REM Crear icono por defecto si no existe
if not exist "assets\whatsapp_icon.ico" (
    echo Creando icono por defecto...
    REM Crear un archivo de icono básico (esto es opcional)
    echo. > assets\whatsapp_icon.ico
)

REM Limpiar builds anteriores
if exist "build" (
    echo Limpiando build anterior...
    rmdir /s /q build
)

if exist "dist" (
    echo Limpiando dist anterior...
    rmdir /s /q dist
)

echo.
echo Iniciando construccion del ejecutable...
echo Esto puede tomar varios minutos...
echo.

REM Construir el ejecutable con configuración optimizada
pyinstaller ^
    --onefile ^
    --windowed ^
    --name "WhatsApp_Llamadas" ^
    --distpath "dist" ^
    --workpath "build" ^
    --specpath "." ^
    --clean ^
    --noconfirm ^
    whatsapp_calls.py

if errorlevel 1 (
    echo.
    echo ERROR: No se pudo crear el ejecutable
    echo.
    echo Posibles soluciones:
    echo 1. Verifique que whatsapp_calls.py existe
    echo 2. Ejecute install_dependencies.bat nuevamente
    echo 3. Verifique que tiene permisos de escritura
    echo.
    pause
    exit /b 1
)

echo.
echo ========================================
echo  CONSTRUCCION COMPLETADA
echo ========================================
echo.

if exist "dist\WhatsApp_Llamadas.exe" (
    echo El ejecutable se ha creado exitosamente:
    echo Ubicacion: %CD%\dist\WhatsApp_Llamadas.exe
    echo.
    echo Abriendo carpeta de destino...
    start dist
) else (
    echo ERROR: El archivo ejecutable no se encontro
    echo Revise los mensajes de error anteriores
)

echo.
pause
