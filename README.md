# 🚀 SIGA Assistant

**SIGA Assistant** es una aplicación de escritorio profesional desarrollada en Python que utiliza inteligencia artificial (Claude de Anthropic) para mejorar descripciones de tareas de programación y diseño de software, y clasificarlas automáticamente según categorías predefinidas.

## ✨ Características

- **Mejora automática de descripciones**: Utiliza IA para corregir ortografía, mejorar gramática y profesionalizar el texto
- **Clasificación inteligente**: Selecciona automáticamente la clasificación, actividad, proyecto y sistema más adecuados
- **Interfaz moderna**: GUI construida con CustomTkinter con tema oscuro
- **Arquitectura profesional**: Implementa principios SOLID y patrones de diseño
- **Código modular**: Fácil de mantener y extender

## 🏗️ Arquitectura

El proyecto sigue principios de diseño robustos:

### Principios Fundamentales

1. **Claridad**: Código legible con nombres descriptivos y estructura simple
2. **Modularidad**: Alta cohesión, bajo acoplamiento entre componentes
3. **Evolución**: Diseñado para crecer y adaptarse fácilmente

### Patrones de Diseño Implementados

- **Repository Pattern**: Para acceso a datos JSON
- **Strategy Pattern**: Para diferentes proveedores de IA
- **Builder Pattern**: Para construcción de servicios complejos
- **Facade Pattern**: Para simplificar interfaces complejas
- **Dependency Injection**: Para desacoplar componentes

### Estructura del Proyecto

```
siga-assistant/
├── config/                      # Configuración
│   ├── settings.py             # Configuración general
│   └── data_loader.py          # Carga de datos JSON
├── services/                    # Servicios de negocio
│   ├── ai_service.py           # Servicio de IA (Anthropic)
│   └── classification_service.py # Clasificación automática
├── ui/                         # Interfaz gráfica
│   ├── main_window.py          # Ventana principal
│   └── components/             # Componentes reutilizables
│       └── custom_widgets.py
├── data/                       # Datos de configuración
│   ├── ClasificacionActividad.json
│   ├── Proyecto.json
│   └── Promt.md
├── .env                        # Variables de entorno
├── .env.example                # Plantilla de configuración
├── requirements.txt            # Dependencias
├── main.py                     # Punto de entrada
└── README.md                   # Este archivo
```

## 📋 Requisitos

- Python 3.10 o superior
- API Key de Anthropic (Claude)

## 🔧 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd siga-assistant
```

### 2. Crear un entorno virtual (recomendado)

```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar API Key de Anthropic

1. Obtén tu API key en: https://console.anthropic.com/
2. Abre el archivo `.env` en el directorio del proyecto
3. Reemplaza `tu_api_key_aqui` con tu API key real:

```env
ANTHROPIC_API_KEY=tu_api_key_real_aqui
```

## 🚀 Uso

### Ejecutar la aplicación

```bash
python main.py
```

### Flujo de trabajo

1. **Ingresar descripción**: Escribe la descripción de tu tarea en el campo de texto
2. **Procesar**: Haz clic en el botón "Procesar"
3. **Revisar resultados**: 
   - La descripción se mejorará automáticamente
   - Los campos de clasificación se llenarán automáticamente
4. **Ajustar si es necesario**: Puedes modificar manualmente cualquier campo
5. **Salir**: Haz clic en "Salir" para cerrar la aplicación

## 📖 Ejemplo de Uso

### Entrada (descripción original):

```
arreglar bug en el modulo de usuarios del sig sapal, el combobox no muestra los datos
```

### Salida (descripción mejorada):

```
Corregir error en el módulo de gestión de usuarios del Sistema de Información 
Geográfica de SAPAL. El control ComboBox no está desplegando correctamente los 
datos de la base de datos. Se requiere revisar la consulta SQL y la vinculación 
de datos con el componente visual.

Clasificación: 02 Desarrollo
Actividad: Creación / modificación de código fuente
Proyecto: SIG SAPAL - Incorporación de mapas
Sistema: TO-APP-SIG SAPAL
```

## 🔍 Componentes Principales

### AIService
Gestiona la comunicación con la API de Anthropic (Claude) para mejorar las descripciones.

```python
from services.ai_service import AIServiceBuilder

ai_service = (
    AIServiceBuilder()
    .with_api_key(api_key)
    .with_model("claude-sonnet-4-5-20250929")
    .with_max_tokens(4000)
    .with_prompt_template(prompt)
    .build()
)

improved = ai_service.improve_description("descripción original")
```

### ClassificationService
Analiza descripciones y las clasifica automáticamente.

```python
from services.classification_service import ClassificationService

classification_service = ClassificationService(
    clasificaciones=clasificaciones_dict,
    proyectos=proyectos_dict
)

result = classification_service.classify_description(descripcion)
print(result.clasificacion, result.actividad, result.proyecto, result.sistema)
```

### DataLoader
Carga y gestiona los datos de configuración desde archivos JSON.

```python
from config.data_loader import DataLoader

data_loader = DataLoader(
    clasificacion_path=Path("data/ClasificacionActividad.json"),
    proyecto_path=Path("data/Proyecto.json"),
    prompt_path=Path("data/Promt.md")
)

clasificaciones = data_loader.get_clasificacion_names()
```

## ⚙️ Configuración

### Variables de Entorno (.env)

```env
# API de Anthropic
ANTHROPIC_API_KEY=tu_api_key_aqui
ANTHROPIC_MODEL=claude-sonnet-4-5-20250929
MAX_TOKENS=4000

# Aplicación
APP_NAME=SIGA Assistant
APP_VERSION=1.0.0
```

### Archivos de Datos

#### ClasificacionActividad.json
Define las clasificaciones y sus actividades asociadas.

#### Proyecto.json
Define los proyectos y sus sistemas asociados.

#### Promt.md
Contiene las instrucciones para la IA sobre cómo mejorar las descripciones.

## 🎨 Personalización

### Cambiar el tema de colores

En `ui/main_window.py`:

```python
ctk.set_appearance_mode("dark")  # "light", "dark", o "system"
ctk.set_default_color_theme("blue")  # "blue", "green", o "dark-blue"
```

### Agregar nuevas clasificaciones

Edita el archivo `data/ClasificacionActividad.json`:

```json
{
  "Nueva Clasificación": {
    "Actividad": [
      "Actividad 1",
      "Actividad 2"
    ]
  }
}
```

### Agregar nuevos proyectos

Edita el archivo `data/Proyecto.json`:

```json
{
  "Nuevo Proyecto": {
    "Sistema": [
      "Sistema 1",
      "Sistema 2"
    ]
  }
}
```

## 🐛 Solución de Problemas

### Error: "ANTHROPIC_API_KEY no está configurada"

**Solución**: Edita el archivo `.env` y agrega tu API key real de Anthropic.

### Error: "Archivo requerido no encontrado"

**Solución**: Verifica que los archivos JSON estén en el directorio `data/`.

### La ventana no responde durante el procesamiento

**Solución**: Esto es normal. El procesamiento se realiza en un hilo separado para no bloquear la UI. Espera a que aparezca el mensaje de éxito.

### Error de importación de módulos

**Solución**: 
1. Asegúrate de tener el entorno virtual activado
2. Reinstala las dependencias: `pip install -r requirements.txt`

## 📚 Documentación de Dependencias

- **anthropic**: Cliente oficial de Python para la API de Claude
- **customtkinter**: Biblioteca moderna de GUI basada en Tkinter
- **python-dotenv**: Gestión de variables de entorno
- **pydantic**: Validación de datos (futuras extensiones)
- **orjson**: Parser JSON rápido

## 🤝 Contribuciones

Para contribuir al proyecto:

1. Mantén los principios de diseño (Claridad, Modularidad, Evolución)
2. Respeta el límite de 500 líneas por archivo
3. Documenta tu código con docstrings
4. Sigue las convenciones de nomenclatura de Python (PEP 8)

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 👤 Autor

Desarrollado siguiendo las mejores prácticas de ingeniería de software y principios de diseño robusto.

## 🔗 Enlaces Útiles

- [Documentación de Anthropic](https://docs.anthropic.com/)
- [CustomTkinter](https://customtkinter.tomschimansky.com/)
- [Python Docs](https://docs.python.org/3/)

---

**Versión**: 1.0.0  
**Última actualización**: Octubre 2025
