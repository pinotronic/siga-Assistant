# 🚀 Guía Rápida de Instalación y Uso - SIGA Assistant

## Instalación Rápida

### 1. Requisitos
- Python 3.10 o superior
- pip (gestor de paquetes de Python)
- API Key de Anthropic (obtén una gratis en https://console.anthropic.com/)

### 2. Instalación

```bash
# 1. Descomprimir el proyecto
cd siga-assistant

# 2. Crear entorno virtual (recomendado)
python -m venv venv

# Activar el entorno virtual:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar API Key
# Edita el archivo .env y reemplaza 'tu_api_key_aqui' con tu API key real
```

### 3. Verificar Instalación

```bash
python verify_installation.py
```

### 4. Ejecutar Demostración (sin GUI)

```bash
python demo.py
```

### 5. Ejecutar Aplicación Completa

```bash
python main.py
```

## Uso Básico

1. **Escribir descripción**: En el campo de texto, escribe una descripción de tu tarea
   
   Ejemplo: 
   ```
   arreglar error en modulo usuarios, combobox no carga datos
   ```

2. **Procesar**: Haz clic en el botón "Procesar"

3. **Resultado**: La aplicación mejorará tu descripción automáticamente:
   ```
   Corregir error en el módulo de gestión de usuarios. El control ComboBox 
   no está cargando correctamente los datos desde la base de datos. Se 
   requiere revisar la consulta SQL y la vinculación de datos con el 
   componente visual.
   ```

4. **Clasificación automática**: Los campos se llenarán automáticamente con:
   - Clasificación
   - Actividad
   - Proyecto
   - Sistema

5. **Ajustar manualmente**: Si es necesario, puedes modificar cualquier campo

## Estructura del Proyecto

```
siga-assistant/
├── config/                 # Configuración
├── services/              # Lógica de negocio
├── ui/                    # Interfaz gráfica
├── data/                  # Datos JSON
├── main.py               # Ejecutar aplicación
├── demo.py               # Demostración sin GUI
└── verify_installation.py # Verificar instalación
```

## Solución Rápida de Problemas

### Error: "ANTHROPIC_API_KEY no está configurada"
**Solución**: Edita `.env` y agrega tu API key real

### Error: "No module named 'tkinter'"
**Solución**: 
- Windows: Reinstala Python con la opción "tcl/tk" marcada
- Linux: `sudo apt-get install python3-tk`
- macOS: `brew install python-tk`

### La aplicación no inicia
**Solución**: Ejecuta `python verify_installation.py` para diagnosticar

## Personalización

### Agregar nuevas clasificaciones
Edita `data/ClasificacionActividad.json`

### Agregar nuevos proyectos
Edita `data/Proyecto.json`

### Modificar instrucciones de IA
Edita `data/Promt.md`

## Contacto y Soporte

- **Documentación completa**: Ver README.md
- **API de Anthropic**: https://docs.anthropic.com/
- **CustomTkinter**: https://customtkinter.tomschimansky.com/

## Licencia

MIT License - Ver README.md para más detalles

---

**Versión**: 1.0.0  
**Última actualización**: Octubre 2025
