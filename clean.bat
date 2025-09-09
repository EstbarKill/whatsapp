@echo off
echo Limpiando archivos temporales...

if exist "build" (
    echo Eliminando carpeta build...
    rmdir /s /q build
)

if exist "dist" (
    echo Eliminando carpeta dist...
    rmdir /s /q dist
)

if exist "*.spec" (
    echo Eliminando archivos .spec...
    del *.spec
)

if exist "__pycache__" (
    echo Eliminando __pycache__...
    rmdir /s /q __pycache__
)

echo Limpieza completada.
pause
