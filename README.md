# WhatsApp Llamadas - Simulador

Una aplicación de escritorio que simula la interfaz de llamadas de WhatsApp en un Samsung A31.

## Características

- Interfaz idéntica a WhatsApp
- Gestión de llamadas de voz y video
- Estados de llamada (contestada, perdida, rechazada)
- Agrupación por fecha (Hoy, Ayer, fechas específicas)
- Formulario completo para agregar/editar llamadas
- Diseño responsive y moderno

## Instalación y Uso

### Opción 1: Ejecutar desde código fuente

1. Asegúrese de tener Python 3.8 o superior instalado
2. Ejecute `install_dependencies.bat` para instalar las dependencias
3. Ejecute `python whatsapp_calls.py` para iniciar la aplicación

### Opción 2: Crear ejecutable (.exe)

1. Ejecute `install_dependencies.bat` para instalar las dependencias
2. Ejecute `build_exe.bat` para crear el archivo .exe
3. El ejecutable se creará en la carpeta `dist/`
4. Ejecute `WhatsApp_Llamadas.exe` para iniciar la aplicación

## Requisitos del Sistema

- Windows 7 o superior
- Python 3.8+ (solo para ejecutar desde código fuente)
- 100 MB de espacio libre en disco

## Estructura de Archivos

\`\`\`
whatsapp-llamadas/
├── whatsapp_calls.py          # Archivo principal de la aplicación
├── requirements.txt           # Dependencias de Python
├── install_dependencies.bat   # Script para instalar dependencias
├── build_exe.bat             # Script para crear el ejecutable
├── whatsapp_calls.spec       # Configuración de PyInstaller
├── assets/                   # Recursos de la aplicación
│   ├── whatsapp_icon.ico     # Icono de la aplicación
│   └── default_avatar.png    # Avatar por defecto
└── dist/                     # Carpeta donde se genera el .exe
    └── WhatsApp_Llamadas.exe # Ejecutable final
\`\`\`

## Funcionalidades

### Lista de Llamadas
- Visualización de llamadas agrupadas por fecha
- Información detallada de cada llamada
- Iconos indicativos del tipo y estado de llamada
- Click para editar llamadas existentes

### Formulario de Llamadas
- Campos para nombre del contacto y número
- Selector de fecha y hora
- Opciones para tipo de llamada (voz/video)
- Configuración de dirección (entrante/saliente)
- Estados de llamada (contestada/perdida/rechazada)

### Interfaz
- Diseño fiel a WhatsApp
- Colores y tipografía originales
- Navegación intuitiva
- Botón flotante para agregar llamadas

## Solución de Problemas

### Error: "Python no está instalado"
- Descargue e instale Python desde https://python.org
- Asegúrese de marcar "Add Python to PATH" durante la instalación

### Error: "PyInstaller no está instalado"
- Ejecute `install_dependencies.bat` primero
- Si persiste el error, ejecute manualmente: `pip install pyinstaller`

### El ejecutable no inicia
- Verifique que todos los archivos estén en la misma carpeta
- Ejecute como administrador si es necesario
- Verifique que no haya antivirus bloqueando el archivo

## Licencia

Este proyecto es solo para fines educativos y de demostración.
\`\`\`

Script de limpieza (opcional):
