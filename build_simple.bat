@echo off
echo Construyendo version simple...

pyinstaller --onefile --windowed --name "WhatsApp_Llamadas_Simple" whatsapp_calls_simple.py

if errorlevel 1 (
    echo Error en la construccion
    pause
    exit /b 1
)

echo Ejecutable creado en dist\WhatsApp_Llamadas_Simple.exe
start dist
pause
