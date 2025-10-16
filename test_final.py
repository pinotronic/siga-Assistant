"""
Script de prueba final para verificar que el combo de sistemas funcione correctamente.
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import settings
from config.data_loader import DataLoader
from services.ai_service import AIServiceBuilder

def test_final_sistema_combo():
    """Prueba final del combo de sistemas."""
    print("🧪 Prueba final del combo de sistemas...")
    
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
        
        # Casos de prueba
        test_cases = [
            "necesito configurar un servidor web",
            "actualizar base de datos postgresql", 
            "desarrollar nueva funcionalidad para SIG SAPAL",
            "hacer mantenimiento preventivo",
            "capacitación en PHP"
        ]
        
        print("\n" + "="*80)
        
        for i, descripcion in enumerate(test_cases, 1):
            print(f"\n🧪 PRUEBA {i}: '{descripcion}'")
            print("-" * 60)
            
            result = ai_service.process_description_with_classification(descripcion)
            
            print(f"📝 Descripción mejorada: {result.get('descripcion', 'No encontrada')[:80]}...")
            print(f"🏷️  Clasificación: '{result.get('clasificacion', 'No encontrada')}'")
            print(f"⚡ Actividad: '{result.get('actividad', 'No encontrada')}'")
            print(f"📁 Proyecto: '{result.get('proyecto', 'No encontrado')}'")
            print(f"💻 Sistema: '{result.get('sistema', 'No encontrado')}'")
            
            # Verificar que el sistema sea válido
            proyecto = result.get('proyecto', '')
            sistema = result.get('sistema', '')
            
            if proyecto and sistema:
                sistemas_disponibles = data_loader.get_sistemas_by_proyecto(proyecto)
                if sistema in sistemas_disponibles:
                    print("✅ Sistema válido y encontrado en el proyecto")
                else:
                    print("❌ Sistema NO válido para este proyecto")
            elif sistema == 'TO_NA-No aplica a ningun sistema':
                print("✅ Sistema correctamente marcado como N/A")
            else:
                print("⚠️  Información incompleta")
        
        print("\n" + "="*80)
        print("✨ Pruebas completadas")
        
    except Exception as e:
        print(f"❌ Error durante las pruebas: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("="*80)
    print("🧪 PRUEBA FINAL: VERIFICACIÓN COMPLETA DEL COMBO DE SISTEMAS")
    print("="*80)
    
    test_final_sistema_combo()