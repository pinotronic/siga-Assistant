"""
Servicio de clasificación automática para SIGA Assistant.

Este módulo analiza descripciones de tareas y las clasifica automáticamente
según las categorías disponibles.

Principios aplicados:
- Claridad: Lógica de clasificación clara y comprensible
- Modularidad: Separación entre análisis y selección
- Evolución: Fácil agregar nuevas estrategias de clasificación
"""

from typing import Dict, List, Any, Tuple
import json
import re


class ClassificationResult:
    """
    Clase que encapsula el resultado de una clasificación.
    
    Proporciona una estructura clara para los resultados.
    """
    
    def __init__(
        self,
        clasificacion: str = "",
        actividad: str = "",
        proyecto: str = "",
        sistema: str = ""
    ) -> None:
        """
        Inicializa el resultado de clasificación.
        
        Args:
            clasificacion: Clasificación seleccionada
            actividad: Actividad seleccionada
            proyecto: Proyecto seleccionado
            sistema: Sistema seleccionado
        """
        self.clasificacion = clasificacion
        self.actividad = actividad
        self.proyecto = proyecto
        self.sistema = sistema
    
    def to_dict(self) -> Dict[str, str]:
        """
        Convierte el resultado a diccionario.
        
        Returns:
            Diccionario con los campos de clasificación
        """
        return {
            "clasificacion": self.clasificacion,
            "actividad": self.actividad,
            "proyecto": self.proyecto,
            "sistema": self.sistema
        }
    
    def __repr__(self) -> str:
        """Representación en string del resultado."""
        return (
            f"ClassificationResult(clasificacion={self.clasificacion}, "
            f"actividad={self.actividad}, proyecto={self.proyecto}, "
            f"sistema={self.sistema})"
        )


class KeywordMatcher:
    """
    Clase para encontrar coincidencias basadas en palabras clave.
    
    Implementa búsqueda flexible de términos en texto.
    """
    
    @staticmethod
    def normalize_text(text: str) -> str:
        """
        Normaliza texto para comparación.
        
        Args:
            text: Texto a normalizar
            
        Returns:
            Texto normalizado (minúsculas, sin acentos básico)
        """
        text = text.lower()
        # Remover caracteres especiales pero mantener espacios
        text = re.sub(r'[^\w\s]', ' ', text)
        return text
    
    @staticmethod
    def find_best_match(
        description: str,
        options: List[str],
        threshold: float = 0.3
    ) -> Tuple[str, float]:
        """
        Encuentra la mejor coincidencia entre opciones.
        
        Args:
            description: Descripción a analizar
            options: Lista de opciones posibles
            threshold: Umbral mínimo de coincidencia
            
        Returns:
            Tupla (mejor_opcion, score) o ("", 0.0) si no hay match
        """
        desc_normalized = KeywordMatcher.normalize_text(description)
        desc_words = set(desc_normalized.split())
        
        best_match = ""
        best_score = 0.0
        
        for option in options:
            option_normalized = KeywordMatcher.normalize_text(option)
            option_words = set(option_normalized.split())
            
            # Calcular score basado en palabras comunes
            if not option_words:
                continue
            
            common_words = desc_words & option_words
            score = len(common_words) / len(option_words)
            
            # También buscar si la opción está contenida en la descripción
            if option_normalized in desc_normalized:
                score += 0.5
            
            if score > best_score:
                best_score = score
                best_match = option
        
        return (best_match, best_score) if best_score >= threshold else ("", 0.0)


class ClassificationService:
    """
    Servicio principal de clasificación automática.
    
    Analiza descripciones y las clasifica según las categorías disponibles.
    """
    
    def __init__(
        self,
        clasificaciones: Dict[str, List[str]],
        proyectos: Dict[str, List[str]]
    ) -> None:
        """
        Inicializa el servicio de clasificación.
        
        Args:
            clasificaciones: Diccionario de clasificaciones y actividades
            proyectos: Diccionario de proyectos y sistemas
        """
        self.clasificaciones = clasificaciones
        self.proyectos = proyectos
        self._keyword_matcher = KeywordMatcher()
    
    def classify_description(
        self, 
        description: str
    ) -> ClassificationResult:
        """
        Clasifica una descripción automáticamente.
        
        Args:
            description: Descripción de la tarea
            
        Returns:
            Resultado de la clasificación
        """
        result = ClassificationResult()
        
        # Intentar extraer de JSON si la descripción lo contiene
        json_result = self._try_extract_from_json(description)
        if json_result:
            return json_result
        
        # Clasificar por palabras clave
        result = self._classify_by_keywords(description)
        
        return result
    
    def _try_extract_from_json(
        self, 
        description: str
    ) -> ClassificationResult | None:
        """
        Intenta extraer clasificación de un JSON en la descripción.
        
        Args:
            description: Descripción que puede contener JSON
            
        Returns:
            ClassificationResult si se encuentra JSON válido, None si no
        """
        try:
            # Buscar JSON en la descripción
            json_match = re.search(
                r'\{[^}]*"clasificacion"[^}]*\}',
                description,
                re.DOTALL
            )
            
            if json_match:
                json_str = json_match.group(0)
                data = json.loads(json_str)
                
                return ClassificationResult(
                    clasificacion=data.get("clasificacion", ""),
                    actividad=data.get("actividad", ""),
                    proyecto=data.get("proyecto", ""),
                    sistema=data.get("sistema", "")
                )
        
        except (json.JSONDecodeError, KeyError):
            pass
        
        return None
    
    def _classify_by_keywords(
        self, 
        description: str
    ) -> ClassificationResult:
        """
        Clasifica por coincidencia de palabras clave.
        
        Args:
            description: Descripción a clasificar
            
        Returns:
            Resultado de clasificación basado en keywords
        """
        result = ClassificationResult()
        
        # Clasificar clasificación
        clasificacion_names = list(self.clasificaciones.keys())
        best_clasificacion, _ = self._keyword_matcher.find_best_match(
            description,
            clasificacion_names
        )
        
        if best_clasificacion:
            result.clasificacion = best_clasificacion
            
            # Clasificar actividad dentro de la clasificación
            actividades = self.clasificaciones[best_clasificacion].get(
                "Actividad", 
                []
            )
            best_actividad, _ = self._keyword_matcher.find_best_match(
                description,
                actividades
            )
            result.actividad = best_actividad
        
        # Clasificar proyecto
        proyecto_names = list(self.proyectos.keys())
        best_proyecto, _ = self._keyword_matcher.find_best_match(
            description,
            proyecto_names
        )
        
        if best_proyecto:
            result.proyecto = best_proyecto
            
            # Clasificar sistema dentro del proyecto
            sistemas = self.proyectos[best_proyecto].get("Sistema", [])
            best_sistema, _ = self._keyword_matcher.find_best_match(
                description,
                sistemas
            )
            result.sistema = best_sistema
        
        return result
    
    def get_classification_suggestions(
        self, 
        description: str,
        top_n: int = 3
    ) -> Dict[str, List[Tuple[str, float]]]:
        """
        Obtiene sugerencias de clasificación con scores.
        
        Args:
            description: Descripción a analizar
            top_n: Número de sugerencias a retornar
            
        Returns:
            Diccionario con sugerencias para cada categoría
        """
        suggestions = {
            "clasificaciones": [],
            "actividades": [],
            "proyectos": [],
            "sistemas": []
        }
        
        # Sugerencias de clasificación
        for clasificacion in self.clasificaciones.keys():
            _, score = self._keyword_matcher.find_best_match(
                description,
                [clasificacion],
                threshold=0.0
            )
            if score > 0:
                suggestions["clasificaciones"].append(
                    (clasificacion, score)
                )
        
        suggestions["clasificaciones"].sort(
            key=lambda x: x[1],
            reverse=True
        )
        suggestions["clasificaciones"] = (
            suggestions["clasificaciones"][:top_n]
        )
        
        # Similar para proyectos
        for proyecto in self.proyectos.keys():
            _, score = self._keyword_matcher.find_best_match(
                description,
                [proyecto],
                threshold=0.0
            )
            if score > 0:
                suggestions["proyectos"].append((proyecto, score))
        
        suggestions["proyectos"].sort(key=lambda x: x[1], reverse=True)
        suggestions["proyectos"] = suggestions["proyectos"][:top_n]
        
        return suggestions
