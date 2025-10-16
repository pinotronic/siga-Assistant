"""
Script de demostración de SIGA Assistant (sin GUI).

Este script demuestra el funcionamiento de los servicios principales
sin necesidad de ejecutar la interfaz gráfica.
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

# Simular una API key para pruebas (el usuario debe usar una real)
import os
os.environ["ANTHROPIC_API_KEY"] = "sk-ant-test-key-demo"

from config.data_loader import DataLoader
from services.classification_service import ClassificationService


def demo_data_loader():
    """Demuestra el funcionamiento del DataLoader."""
    print("\n" + "="*60)
    print("📂 Demostración: DataLoader")
    print("="*60 + "\n")
    
    data_loader = DataLoader(
        clasificacion_path=Path("data/ClasificacionActividad.json"),
        proyecto_path=Path("data/Proyecto.json"),
        prompt_path=Path("data/Promt.md")
    )
    
    # Mostrar clasificaciones
    print("Clasificaciones disponibles:")
    for clasificacion in data_loader.get_clasificacion_names():
        print(f"  • {clasificacion}")
    
    print("\n" + "-"*60 + "\n")
    
    # Mostrar proyectos
    print("Proyectos disponibles:")
    for proyecto in data_loader.get_proyecto_names():
        print(f"  • {proyecto}")
    
    print("\n" + "-"*60 + "\n")
    
    # Mostrar actividades de una clasificación
    clasificacion_ejemplo = "02 Desarrollo"
    actividades = data_loader.get_actividades_by_clasificacion(
        clasificacion_ejemplo
    )
    print(f"Actividades de '{clasificacion_ejemplo}':")
    for actividad in actividades[:5]:  # Mostrar solo las primeras 5
        print(f"  • {actividad}")
    if len(actividades) > 5:
        print(f"  ... y {len(actividades) - 5} más")
    
    print("\n" + "-"*60 + "\n")
    
    # Mostrar sistemas de un proyecto
    proyecto_ejemplo = "SIG SAPAL - Incorporacion de mapas"
    sistemas = data_loader.get_sistemas_by_proyecto(proyecto_ejemplo)
    print(f"Sistemas de '{proyecto_ejemplo}':")
    for sistema in sistemas[:5]:  # Mostrar solo los primeros 5
        print(f"  • {sistema}")
    if len(sistemas) > 5:
        print(f"  ... y {len(sistemas) - 5} más")
    
    return data_loader


def demo_classification_service(data_loader):
    """Demuestra el funcionamiento del ClassificationService."""
    print("\n" + "="*60)
    print("🏷️  Demostración: ClassificationService")
    print("="*60 + "\n")
    
    classification_service = ClassificationService(
        clasificaciones=data_loader.get_clasificaciones(),
        proyectos=data_loader.get_proyectos()
    )
    
    # Ejemplos de descripciones
    ejemplos = [
        "Crear código para el módulo de usuarios en el SIG SAPAL",
        "Realizar pruebas de integración del sistema de mapas",
        "Diseñar diagrama de base de datos para nuevo proyecto",
        "Análisis de requerimientos del cliente para módulo de reportes",
        "Implementar servidor de aplicaciones para SIG SAPAL"
    ]
    
    print("Clasificación automática de descripciones:\n")
    
    for i, descripcion in enumerate(ejemplos, 1):
        print(f"{i}. Descripción:")
        print(f"   '{descripcion}'\n")
        
        result = classification_service.classify_description(descripcion)
        
        print(f"   Clasificación: {result.clasificacion or '(no detectada)'}")
        print(f"   Actividad: {result.actividad or '(no detectada)'}")
        print(f"   Proyecto: {result.proyecto or '(no detectado)'}")
        print(f"   Sistema: {result.sistema or '(no detectado)'}")
        print("\n" + "-"*60 + "\n")


def demo_prompt_template(data_loader):
    """Demuestra la plantilla de prompt para la IA."""
    print("\n" + "="*60)
    print("📝 Demostración: Prompt Template")
    print("="*60 + "\n")
    
    prompt = data_loader.get_prompt_template()
    
    print("Instrucciones para la IA (Promt.md):")
    print("-"*60)
    print(prompt)
    print("-"*60)


def demo_statistics(data_loader):
    """Muestra estadísticas de los datos."""
    print("\n" + "="*60)
    print("📊 Estadísticas del Sistema")
    print("="*60 + "\n")
    
    clasificaciones = data_loader.get_clasificaciones()
    proyectos = data_loader.get_proyectos()
    
    # Contar actividades totales
    total_actividades = sum(
        len(data.get("Actividad", []))
        for data in clasificaciones.values()
    )
    
    # Contar sistemas totales
    total_sistemas = sum(
        len(data.get("Sistema", []))
        for data in proyectos.values()
    )
    
    print(f"Total de Clasificaciones: {len(clasificaciones)}")
    print(f"Total de Actividades: {total_actividades}")
    print(f"Total de Proyectos: {len(proyectos)}")
    print(f"Total de Sistemas: {total_sistemas}")
    
    print("\n" + "-"*60 + "\n")
    
    print("Distribución de Actividades por Clasificación:")
    for clasificacion, data in clasificaciones.items():
        count = len(data.get("Actividad", []))
        print(f"  {clasificacion}: {count} actividades")
    
    print("\n" + "-"*60 + "\n")
    
    print("Distribución de Sistemas por Proyecto:")
    for proyecto, data in proyectos.items():
        count = len(data.get("Sistema", []))
        print(f"  {proyecto}: {count} sistemas")


def main():
    """Función principal de demostración."""
    print("\n" + "="*70)
    print("🚀 SIGA Assistant - Demostración de Servicios")
    print("="*70)
    print("\nEsta demostración muestra el funcionamiento de los servicios")
    print("principales sin necesidad de ejecutar la interfaz gráfica.\n")
    
    try:
        # Cargar datos
        data_loader = demo_data_loader()
        
        # Demostrar clasificación
        demo_classification_service(data_loader)
        
        # Mostrar prompt template
        demo_prompt_template(data_loader)
        
        # Mostrar estadísticas
        demo_statistics(data_loader)
        
        # Información sobre AI Service
        print("\n" + "="*70)
        print("🤖 Servicio de IA (AI Service)")
        print("="*70 + "\n")
        print("El servicio de IA utiliza la API de Anthropic (Claude) para:")
        print("  • Mejorar la ortografía y gramática de las descripciones")
        print("  • Profesionalizar el lenguaje técnico")
        print("  • Expandir descripciones cortas con contexto relevante")
        print("  • Sugerir clasificaciones basadas en el contenido")
        print("\nPara utilizar el servicio de IA, necesitas:")
        print("  1. Una API key válida de Anthropic")
        print("  2. Configurarla en el archivo .env")
        print("  3. Ejecutar la aplicación completa con: python main.py")
        
        print("\n" + "="*70)
        print("✨ Demostración completada exitosamente")
        print("="*70 + "\n")
        
        print("Próximos pasos:")
        print("  1. Configura tu ANTHROPIC_API_KEY en el archivo .env")
        print("  2. Ejecuta: python main.py")
        print("  3. ¡Comienza a mejorar tus descripciones de tareas!\n")
        
    except Exception as e:
        print(f"\n❌ Error durante la demostración: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
