"""
Módulo de carga de datos para SIGA Assistant.

Este módulo implementa el patrón Repository para abstraer el acceso
a los datos almacenados en archivos JSON.

Principios aplicados:
- Claridad: Interfaces simples y claras
- Modularidad: Separación entre datos y lógica de negocio
- Evolución: Fácil cambiar la fuente de datos (JSON, DB, API)
"""

import json
from pathlib import Path
from typing import Dict, List, Any
from abc import ABC, abstractmethod


class DataRepository(ABC):
    """
    Clase abstracta que define la interfaz para repositorios de datos.
    
    Implementa el patrón Repository para abstraer el acceso a datos.
    """
    
    @abstractmethod
    def load(self) -> Dict[str, Any]:
        """
        Carga los datos desde la fuente.
        
        Returns:
            Diccionario con los datos cargados
        """
        pass


class JSONFileRepository(DataRepository):
    """
    Repositorio que carga datos desde archivos JSON.
    
    Esta implementación permite cambiar fácilmente a otra fuente
    de datos sin afectar el código que usa el repositorio.
    """
    
    def __init__(self, file_path: Path) -> None:
        """
        Inicializa el repositorio con la ruta del archivo JSON.
        
        Args:
            file_path: Ruta al archivo JSON
        """
        self.file_path = file_path
        self._validate_file()
    
    def _validate_file(self) -> None:
        """
        Valida que el archivo existe y es un JSON válido.
        
        Raises:
            FileNotFoundError: Si el archivo no existe
            ValueError: Si el archivo no es un JSON válido
        """
        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Archivo no encontrado: {self.file_path}"
            )
        
        if not self.file_path.suffix == ".json":
            raise ValueError(
                f"El archivo debe ser JSON: {self.file_path}"
            )
    
    def load(self) -> Dict[str, Any]:
        """
        Carga los datos desde el archivo JSON.
        
        Returns:
            Diccionario con los datos del archivo JSON
            
        Raises:
            json.JSONDecodeError: Si el archivo no contiene JSON válido
        """
        with open(self.file_path, "r", encoding="utf-8") as file:
            return json.load(file)


class TextFileRepository:
    """
    Repositorio que carga datos desde archivos de texto.
    """
    
    def __init__(self, file_path: Path) -> None:
        """
        Inicializa el repositorio con la ruta del archivo de texto.
        
        Args:
            file_path: Ruta al archivo de texto
        """
        self.file_path = file_path
        self._validate_file()
    
    def _validate_file(self) -> None:
        """
        Valida que el archivo existe.
        
        Raises:
            FileNotFoundError: Si el archivo no existe
        """
        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Archivo no encontrado: {self.file_path}"
            )
    
    def load(self) -> str:
        """
        Carga el contenido del archivo de texto.
        
        Returns:
            Contenido del archivo como string
        """
        with open(self.file_path, "r", encoding="utf-8") as file:
            return file.read()


class DataLoader:
    """
    Clase que gestiona la carga de todos los datos de la aplicación.
    
    Actúa como una fachada (Facade Pattern) para simplificar el acceso
    a múltiples repositorios de datos.
    """
    
    def __init__(
        self,
        clasificacion_path: Path,
        proyecto_path: Path,
        prompt_path: Path
    ) -> None:
        """
        Inicializa el cargador de datos con las rutas de los archivos.
        
        Args:
            clasificacion_path: Ruta al archivo ClasificacionActividad.json
            proyecto_path: Ruta al archivo Proyecto.json
            prompt_path: Ruta al archivo Promt.md
        """
        self._clasificacion_repo = JSONFileRepository(clasificacion_path)
        self._proyecto_repo = JSONFileRepository(proyecto_path)
        self._prompt_repo = TextFileRepository(prompt_path)
        
        # Cache de datos cargados
        self._clasificacion_data: Dict[str, Any] | None = None
        self._proyecto_data: Dict[str, Any] | None = None
        self._prompt_text: str | None = None
    
    def get_clasificaciones(self) -> Dict[str, List[str]]:
        """
        Obtiene las clasificaciones de actividades.
        
        Returns:
            Diccionario con clasificaciones y sus actividades
        """
        if self._clasificacion_data is None:
            self._clasificacion_data = self._clasificacion_repo.load()
        return self._clasificacion_data
    
    def get_clasificacion_names(self) -> List[str]:
        """
        Obtiene la lista de nombres de clasificaciones.
        
        Returns:
            Lista de nombres de clasificaciones
        """
        return list(self.get_clasificaciones().keys())
    
    def get_actividades_by_clasificacion(
        self, 
        clasificacion: str
    ) -> List[str]:
        """
        Obtiene las actividades de una clasificación específica.
        
        Args:
            clasificacion: Nombre de la clasificación
            
        Returns:
            Lista de actividades de la clasificación
        """
        clasificaciones = self.get_clasificaciones()
        if clasificacion in clasificaciones:
            return clasificaciones[clasificacion].get("Actividad", [])
        return []
    
    def get_proyectos(self) -> Dict[str, List[str]]:
        """
        Obtiene los proyectos y sus sistemas.
        
        Returns:
            Diccionario con proyectos y sus sistemas
        """
        if self._proyecto_data is None:
            self._proyecto_data = self._proyecto_repo.load()
        return self._proyecto_data
    
    def get_proyecto_names(self) -> List[str]:
        """
        Obtiene la lista de nombres de proyectos.
        
        Returns:
            Lista de nombres de proyectos
        """
        return list(self.get_proyectos().keys())
    
    def get_sistemas_by_proyecto(self, proyecto: str) -> List[str]:
        """
        Obtiene los sistemas de un proyecto específico.
        
        Args:
            proyecto: Nombre del proyecto
            
        Returns:
            Lista de sistemas del proyecto
        """
        proyectos = self.get_proyectos()
        if proyecto in proyectos:
            return proyectos[proyecto].get("Sistema", [])
        return []
    
    def get_prompt_template(self) -> str:
        """
        Obtiene la plantilla de prompt para la IA.
        
        Returns:
            Texto del prompt template
        """
        if self._prompt_text is None:
            self._prompt_text = self._prompt_repo.load()
        return self._prompt_text
    
    def reload_all(self) -> None:
        """
        Recarga todos los datos desde los archivos.
        
        Útil si los archivos cambian durante la ejecución.
        """
        self._clasificacion_data = None
        self._proyecto_data = None
        self._prompt_text = None
