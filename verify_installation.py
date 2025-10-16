"""
Script de verificación de instalación de SIGA Assistant.

Verifica que todas las dependencias y módulos estén correctamente instalados.
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))


def verify_dependencies():
    """Verifica que las dependencias estén instaladas."""
    print("\n" + "="*60)
    print("🔍 Verificando dependencias...")
    print("="*60 + "\n")
    
    dependencies = [
        ("anthropic", "Cliente de Anthropic"),
        ("customtkinter", "Biblioteca de GUI"),
        ("dotenv", "Gestión de variables de entorno"),
        ("pydantic", "Validación de datos"),
        ("orjson", "Parser JSON")
    ]
    
    all_ok = True
    for module_name, description in dependencies:
        try:
            __import__(module_name)
            print(f"✓ {description}: {module_name}")
        except ImportError:
            print(f"✗ {description}: {module_name} - NO INSTALADO")
            all_ok = False
    
    return all_ok


def verify_project_structure():
    """Verifica que la estructura del proyecto sea correcta."""
    print("\n" + "="*60)
    print("📁 Verificando estructura del proyecto...")
    print("="*60 + "\n")
    
    required_dirs = [
        "config",
        "services",
        "ui",
        "ui/components",
        "data"
    ]
    
    required_files = [
        "config/__init__.py",
        "config/settings.py",
        "config/data_loader.py",
        "services/__init__.py",
        "services/ai_service.py",
        "services/classification_service.py",
        "ui/__init__.py",
        "ui/main_window.py",
        "ui/components/__init__.py",
        "ui/components/custom_widgets.py",
        "data/ClasificacionActividad.json",
        "data/Proyecto.json",
        "data/Promt.md",
        "main.py",
        "requirements.txt",
        ".env"
    ]
    
    all_ok = True
    
    # Verificar directorios
    for dir_name in required_dirs:
        dir_path = Path(dir_name)
        if dir_path.exists():
            print(f"✓ Directorio: {dir_name}")
        else:
            print(f"✗ Directorio faltante: {dir_name}")
            all_ok = False
    
    print()
    
    # Verificar archivos
    for file_name in required_files:
        file_path = Path(file_name)
        if file_path.exists():
            print(f"✓ Archivo: {file_name}")
        else:
            print(f"✗ Archivo faltante: {file_name}")
            all_ok = False
    
    return all_ok


def verify_data_files():
    """Verifica que los archivos de datos sean válidos."""
    print("\n" + "="*60)
    print("📄 Verificando archivos de datos...")
    print("="*60 + "\n")
    
    import json
    
    all_ok = True
    
    # Verificar ClasificacionActividad.json
    try:
        with open("data/ClasificacionActividad.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            clasificaciones = len(data)
            print(f"✓ ClasificacionActividad.json: {clasificaciones} clasificaciones")
    except Exception as e:
        print(f"✗ Error en ClasificacionActividad.json: {e}")
        all_ok = False
    
    # Verificar Proyecto.json
    try:
        with open("data/Proyecto.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            proyectos = len(data)
            print(f"✓ Proyecto.json: {proyectos} proyectos")
    except Exception as e:
        print(f"✗ Error en Proyecto.json: {e}")
        all_ok = False
    
    # Verificar Promt.md
    try:
        with open("data/Promt.md", "r", encoding="utf-8") as f:
            content = f.read()
            words = len(content.split())
            print(f"✓ Promt.md: {words} palabras")
    except Exception as e:
        print(f"✗ Error en Promt.md: {e}")
        all_ok = False
    
    return all_ok


def verify_env_file():
    """Verifica el archivo .env."""
    print("\n" + "="*60)
    print("🔐 Verificando configuración...")
    print("="*60 + "\n")
    
    from dotenv import load_dotenv
    import os
    
    load_dotenv()
    
    api_key = os.getenv("ANTHROPIC_API_KEY", "")
    
    if not api_key or api_key == "tu_api_key_aqui":
        print("⚠️  ANTHROPIC_API_KEY no está configurada")
        print("\n   Para configurar la API key:")
        print("   1. Abre el archivo .env")
        print("   2. Reemplaza 'tu_api_key_aqui' con tu API key real")
        print("   3. Obtén tu API key en: https://console.anthropic.com/")
        return False
    else:
        print(f"✓ ANTHROPIC_API_KEY configurada (longitud: {len(api_key)})")
        return True


def main():
    """Función principal de verificación."""
    print("\n" + "="*60)
    print("🚀 SIGA Assistant - Verificación de Instalación")
    print("="*60)
    
    results = []
    
    # Ejecutar verificaciones
    results.append(("Dependencias", verify_dependencies()))
    results.append(("Estructura", verify_project_structure()))
    results.append(("Datos", verify_data_files()))
    results.append(("Configuración", verify_env_file()))
    
    # Resumen
    print("\n" + "="*60)
    print("📊 Resumen de Verificación")
    print("="*60 + "\n")
    
    all_ok = True
    for name, result in results:
        status = "✓ OK" if result else "✗ FALLO"
        print(f"{status}: {name}")
        if not result:
            all_ok = False
    
    print("\n" + "="*60)
    if all_ok:
        print("✨ Instalación completada correctamente")
        print("\nPuedes ejecutar la aplicación con: python main.py")
    else:
        print("⚠️  Hay problemas que deben resolverse")
        print("\nPor favor, corrige los problemas indicados arriba")
    print("="*60 + "\n")
    
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
