"""
Punto de entrada principal de SIGA Assistant.

Este módulo inicializa y coordina todos los componentes de la aplicación.

Principios aplicados:
- Claridad: Flujo de inicialización claro
- Modularidad: Uso de Dependency Injection
- Evolución: Fácil agregar nuevos componentes
"""

import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent))

from config.settings import settings
from config.data_loader import DataLoader
from services.ai_service import AIServiceBuilder
from services.classification_service import ClassificationService
from ui.main_window import MainWindow


class ApplicationBootstrapper:
    """
    Clase que coordina la inicialización de la aplicación.
    
    Implementa el patrón Bootstrapper para configurar e iniciar
    todos los componentes necesarios.
    """
    
    def __init__(self) -> None:
        """Inicializa el bootstrapper."""
        self._data_loader: DataLoader | None = None
        self._ai_service = None
        self._classification_service = None
    
    def initialize_data_loader(self) -> DataLoader:
        """
        Inicializa el cargador de datos.
        
        Returns:
            Instancia configurada de DataLoader
        """
        print("📂 Cargando datos de configuración...")
        
        data_loader = DataLoader(
            clasificacion_path=settings.CLASIFICACION_FILE,
            proyecto_path=settings.PROYECTO_FILE,
            prompt_path=settings.PROMPT_FILE
        )
        
        # Validar que los datos se cargaron correctamente
        clasificaciones = data_loader.get_clasificacion_names()
        proyectos = data_loader.get_proyecto_names()
        
        print(f"  ✓ Clasificaciones cargadas: {len(clasificaciones)}")
        print(f"  ✓ Proyectos cargados: {len(proyectos)}")
        
        self._data_loader = data_loader
        return data_loader
    
    def initialize_ai_service(self, data_loader: DataLoader):
        """
        Inicializa el servicio de IA.
        
        Args:
            data_loader: Cargador de datos para obtener el prompt
            
        Returns:
            Instancia configurada de AIService
        """
        print("🤖 Inicializando servicio de IA...")
        
        prompt_template = data_loader.get_prompt_template()
        
        ai_service = (
            AIServiceBuilder()
            .with_api_key(settings.ANTHROPIC_API_KEY)
            .with_model(settings.ANTHROPIC_MODEL)
            .with_max_tokens(settings.MAX_TOKENS)
            .with_prompt_template(prompt_template)
            .with_data_loader(data_loader)
            .build()
        )
        
        print(f"  ✓ Modelo: {settings.ANTHROPIC_MODEL}")
        print(f"  ✓ Max tokens: {settings.MAX_TOKENS}")
        
        self._ai_service = ai_service
        return ai_service
    
    def initialize_classification_service(
        self, 
        data_loader: DataLoader
    ) -> ClassificationService:
        """
        Inicializa el servicio de clasificación.
        
        Args:
            data_loader: Cargador de datos
            
        Returns:
            Instancia configurada de ClassificationService
        """
        print("🏷️  Inicializando servicio de clasificación...")
        
        classification_service = ClassificationService(
            clasificaciones=data_loader.get_clasificaciones(),
            proyectos=data_loader.get_proyectos()
        )
        
        print("  ✓ Servicio de clasificación listo")
        
        self._classification_service = classification_service
        return classification_service
    
    def create_main_window(self) -> MainWindow:
        """
        Crea la ventana principal de la aplicación.
        
        Returns:
            Instancia de la ventana principal
        """
        if not all([
            self._data_loader, 
            self._ai_service, 
            self._classification_service
        ]):
            raise RuntimeError(
                "Debe inicializar todos los servicios antes de crear "
                "la ventana principal"
            )
        
        print("🖥️  Creando interfaz gráfica...")
        
        window = MainWindow(
            title=settings.get_window_title(),
            ai_service=self._ai_service,
            classification_service=self._classification_service,
            data_loader=self._data_loader
        )
        
        print("  ✓ Interfaz gráfica creada")
        
        return window
    
    def bootstrap(self) -> MainWindow:
        """
        Ejecuta el proceso completo de inicialización.
        
        Returns:
            Ventana principal lista para ejecutarse
        """
        print("\n" + "="*60)
        print("🚀 Iniciando SIGA Assistant")
        print("="*60 + "\n")
        
        try:
            # Inicializar componentes en orden
            data_loader = self.initialize_data_loader()
            ai_service = self.initialize_ai_service(data_loader)
            classification_service = self.initialize_classification_service(
                data_loader
            )
            
            # Crear ventana principal
            window = self.create_main_window()
            
            print("\n" + "="*60)
            print("✨ SIGA Assistant iniciado correctamente")
            print("="*60 + "\n")
            
            return window
        
        except Exception as e:
            print(f"\n❌ Error al iniciar la aplicación: {str(e)}")
            raise


def main() -> None:
    """
    Función principal de la aplicación.
    
    Coordina la inicialización y ejecución de la aplicación.
    """
    try:
        # Crear bootstrapper e inicializar aplicación
        bootstrapper = ApplicationBootstrapper()
        window = bootstrapper.bootstrap()
        
        # Ejecutar aplicación
        window.run()
    
    except ValueError as e:
        # Error de configuración (probablemente API key)
        print("\n" + "="*60)
        print("⚠️  ERROR DE CONFIGURACIÓN")
        print("="*60)
        print(f"\n{str(e)}\n")
        print("Por favor:")
        print("1. Abre el archivo .env en el directorio del proyecto")
        print("2. Reemplaza 'tu_api_key_aqui' con tu API key de Anthropic")
        print("3. Guarda el archivo y vuelve a ejecutar la aplicación\n")
        print("Obtén tu API key en: https://console.anthropic.com/")
        print("="*60 + "\n")
        sys.exit(1)
    
    except FileNotFoundError as e:
        # Error de archivos faltantes
        print("\n" + "="*60)
        print("⚠️  ERROR DE ARCHIVOS")
        print("="*60)
        print(f"\n{str(e)}\n")
        print("Asegúrate de que todos los archivos necesarios estén presentes.")
        print("="*60 + "\n")
        sys.exit(1)
    
    except Exception as e:
        # Error general
        print("\n" + "="*60)
        print("❌ ERROR INESPERADO")
        print("="*60)
        print(f"\n{str(e)}\n")
        print("Por favor, revisa la configuración e intenta de nuevo.")
        print("="*60 + "\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
