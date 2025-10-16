"""
Script de debugging para verificar el problema del combo de sistemas.
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import settings
from config.data_loader import DataLoader
from services.ai_service import AIServiceBuilder

def debug_sistema_combo():
    """Debug del problema del combo de sistemas."""
    print("🔍 Debugging del problema del combo de sistemas...")
    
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
        
        print("\n📋 Datos disponibles:")
        
        # Mostrar proyectos disponibles
        proyectos = data_loader.get_proyecto_names()
        print(f"🗂️  Proyectos disponibles: {proyectos}")
        
        # Mostrar sistemas por cada proyecto
        for proyecto in proyectos:
            sistemas = data_loader.get_sistemas_by_proyecto(proyecto)
            print(f"💻 Sistemas en '{proyecto}': {len(sistemas)} sistemas")
            for i, sistema in enumerate(sistemas[:3]):  # Solo primeros 3
                print(f"   {i+1}. {sistema}")
            if len(sistemas) > 3:
                print(f"   ... y {len(sistemas) - 3} más")
        
        print("\n🧪 Probando procesamiento de IA...")
        
        # Probar con una descripción que debería generar un sistema
        test_description = "necesito actualizar el sistema de facturacion del sistema integral"
        
        print(f"📝 Descripción de prueba: '{test_description}'")
        print("⏳ Procesando...")
        
        result = ai_service.process_description_with_classification(test_description)
        
        print(f"\n📊 Resultado del procesamiento:")
        print(f"📝 Descripción: {result.get('descripcion', 'No encontrada')[:100]}...")
        print(f"🏷️  Clasificación: '{result.get('clasificacion', 'No encontrada')}'")
        print(f"⚡ Actividad: '{result.get('actividad', 'No encontrada')}'")
        print(f"📁 Proyecto: '{result.get('proyecto', 'No encontrado')}'")
        print(f"💻 Sistema: '{result.get('sistema', 'No encontrado')}'")
        
        # Verificar si el proyecto devuelto tiene sistemas
        proyecto_resultado = result.get('proyecto', '')
        if proyecto_resultado:
            sistemas_disponibles = data_loader.get_sistemas_by_proyecto(proyecto_resultado)
            print(f"\n🔍 Verificando proyecto '{proyecto_resultado}':")
            print(f"   Sistemas disponibles: {len(sistemas_disponibles)}")
            
            sistema_resultado = result.get('sistema', '')
            if sistema_resultado:
                if sistema_resultado in sistemas_disponibles:
                    print(f"   ✅ Sistema '{sistema_resultado}' encontrado en la lista")
                else:
                    print(f"   ❌ Sistema '{sistema_resultado}' NO encontrado en la lista")
                    print(f"   📋 Sistemas disponibles:")
                    for sistema in sistemas_disponibles[:5]:
                        print(f"      - {sistema}")
            else:
                print(f"   ⚠️  No se devolvió sistema específico")
        else:
            print(f"   ❌ No se devolvió proyecto")
        
    except Exception as e:
        print(f"❌ Error durante el debugging: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    print("="*60)
    print("🔍 DEBUG: PROBLEMA DEL COMBO DE SISTEMAS")
    print("="*60)
    
    debug_sistema_combo()