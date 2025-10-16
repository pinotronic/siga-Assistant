"""
Módulo de configuración de la aplicación SIGA Assistant.

Este módulo gestiona la configuración de la aplicación, incluyendo
variables de entorno y rutas de archivos.

Principios aplicados:
- Claridad: Nombres descriptivos y código simple
- Modularidad: Separación de responsabilidades
- Evolución: Fácil de extender con nuevas configuraciones
"""

import os
from pathlib import Path
from typing import Final
from dotenv import load_dotenv


class Settings:
    """
    Clase de configuración que gestiona todas las variables de entorno
    y rutas del proyecto.
    
    Utiliza el patrón Singleton implícito al ser instanciada una sola vez.
    """
    
    def __init__(self) -> None:
        """Inicializa la configuración cargando variables de entorno."""
        # Cargar variables de entorno desde .env
        self._load_environment()
        
        # Configuración de rutas
        self.BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent
        self.DATA_DIR: Final[Path] = self.BASE_DIR / "data"
        
        # Rutas de archivos de datos
        self.CLASIFICACION_FILE: Final[Path] = (
            self.DATA_DIR / "ClasificacionActividad.json"
        )
        self.PROYECTO_FILE: Final[Path] = self.DATA_DIR / "Proyecto.json"
        self.PROMPT_FILE: Final[Path] = self.DATA_DIR / "Promt.md"
        
        # Configuración de la API de Anthropic
        self.ANTHROPIC_API_KEY: str = self._get_env_var("ANTHROPIC_API_KEY")
        self.ANTHROPIC_MODEL: str = self._get_env_var(
            "ANTHROPIC_MODEL", 
            "claude-sonnet-4-5-20250929"
        )
        self.MAX_TOKENS: int = int(self._get_env_var("MAX_TOKENS", "4000"))
        
        # Configuración de la aplicación
        self.APP_NAME: str = self._get_env_var("APP_NAME", "SIGA Assistant")
        self.APP_VERSION: str = self._get_env_var("APP_VERSION", "1.0.0")
        
        # Validar configuración crítica
        self._validate_config()
    
    def _load_environment(self) -> None:
        """Carga las variables de entorno desde el archivo .env."""
        env_file = Path(__file__).resolve().parent.parent / ".env"
        if env_file.exists():
            load_dotenv(env_file)
    
    def _get_env_var(self, key: str, default: str = "") -> str:
        """
        Obtiene una variable de entorno con un valor por defecto.
        
        Args:
            key: Nombre de la variable de entorno
            default: Valor por defecto si la variable no existe
            
        Returns:
            Valor de la variable de entorno o el valor por defecto
        """
        return os.getenv(key, default)
    
    def _validate_config(self) -> None:
        """
        Valida que la configuración crítica esté presente.
        
        Raises:
            ValueError: Si falta configuración crítica
        """
        if not self.ANTHROPIC_API_KEY or self.ANTHROPIC_API_KEY == "tu_api_key_aqui":
            raise ValueError(
                "ANTHROPIC_API_KEY no está configurada correctamente. "
                "Por favor, edita el archivo .env y agrega tu API key de Anthropic."
            )
        
        # Validar existencia de archivos de datos
        required_files = [
            self.CLASIFICACION_FILE,
            self.PROYECTO_FILE,
            self.PROMPT_FILE
        ]
        
        for file_path in required_files:
            if not file_path.exists():
                raise FileNotFoundError(
                    f"Archivo requerido no encontrado: {file_path}"
                )
    
    def get_window_title(self) -> str:
        """
        Obtiene el título de la ventana principal.
        
        Returns:
            Título formateado con nombre y versión
        """
        return f"{self.APP_NAME} v{self.APP_VERSION}"


# Instancia global de configuración
settings = Settings()
