"""
Script de prueba para verificar el parseo de respuestas de IA.
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import settings
from config.data_loader import DataLoader
from services.ai_service import AIServiceBuilder

def test_ai_response_parsing():
    """Prueba el parseo de respuestas de IA."""
    print("🧪 Probando parseo de respuestas de IA...")
    
    try:
        # Cargar datos
        data_loader = DataLoader(
            clasificacion_path=settings.CLASIFICACION_FILE,
            proyecto_path=settings.PROYECTO_FILE,
            prompt_path=settings.PROMPT_FILE
        )
        
        # Crear servicio de IA
        ai_service = (
            AIServiceBuilder()
            .with_api_key(settings.ANTHROPIC_API_KEY)
            .with_model(settings.ANTHROPIC_MODEL)
            .with_max_tokens(settings.MAX_TOKENS)
            .with_prompt_template(data_loader.get_prompt_template())
            .with_data_loader(data_loader)
            .build()
        )
        
        # Ejemplo de respuesta JSON simulada
        test_response = """{
            "descripcion_corta": "Actualización del módulo de facturación del sistema integral",
            "descripcion": "Actualización del sistema de facturación para mejorar la eficiencia",
            "clasificacion": "Desarrollo",
            "actividad": "Programación",
            "proyecto": "Sistema Integral",
            "sistema": "Facturación"
        }"""
        
        # Probar el parseo
        parsed = ai_service._parse_ai_response(test_response)
        
        if parsed:
            print("✅ Parseo exitoso:")
            print(f"   � Descripción Corta: {parsed.get('descripcion_corta', 'No encontrada')}")
            print(f"   �📝 Descripción: {parsed.get('descripcion', 'No encontrada')}")
            print(f"   🏷️  Clasificación: {parsed.get('clasificacion', 'No encontrada')}")
            print(f"   ⚡ Actividad: {parsed.get('actividad', 'No encontrada')}")
            print(f"   📁 Proyecto: {parsed.get('proyecto', 'No encontrado')}")
            print(f"   💻 Sistema: {parsed.get('sistema', 'No encontrado')}")
        else:
            print("❌ Error en el parseo")
        
        print("\n🔄 Probando función completa con descripción de prueba...")
        
        # Probar con una descripción simple
        test_description = "necesito actualizar el sistema de facturacion"
        
        print(f"📝 Descripción original: {test_description}")
        print("⏳ Procesando con IA...")
        
        result = ai_service.process_description_with_classification(test_description)
        
        print("✅ Resultado:")
        print(f"   � Descripción Corta: {result.get('descripcion_corta', 'No encontrada')}")
        print(f"   �📝 Descripción mejorada: {result.get('descripcion', 'No encontrada')}")
        print(f"   🏷️  Clasificación: {result.get('clasificacion', 'No encontrada')}")
        print(f"   ⚡ Actividad: {result.get('actividad', 'No encontrada')}")
        print(f"   📁 Proyecto: {result.get('proyecto', 'No encontrado')}")
        print(f"   💻 Sistema: {result.get('sistema', 'No encontrado')}")
        
    except Exception as e:
        print(f"❌ Error durante la prueba: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    print("="*60)
    print("🧪 PRUEBA DE FUNCIONALIDAD DE PARSEO")
    print("="*60)
    
    success = test_ai_response_parsing()
    
    if success:
        print("\n" + "="*60)
        print("✨ ¡Todas las pruebas pasaron exitosamente!")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("❌ Algunas pruebas fallaron")
        print("="*60)