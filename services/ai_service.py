"""
Servicio de Inteligencia Artificial para SIGA Assistant.

Este módulo gestiona la comunicación con la API de Anthropic (Claude)
para mejorar las descripciones de tareas.

Principios aplicados:
- Claridad: API simple y clara
- Modularidad: Separación de responsabilidades
- Evolución: Fácil cambiar el proveedor de IA
"""

from typing import Protocol, Dict, Any
from abc import ABC, abstractmethod
import anthropic
from anthropic.types import Message
import json
import re


class AIStrategy(Protocol):
    """
    Protocolo que define la interfaz para estrategias de IA.
    
    Permite implementar diferentes proveedores de IA sin cambiar
    el código que usa el servicio.
    """
    
    def process_text(
        self, 
        user_input: str, 
        system_prompt: str
    ) -> str:
        """
        Procesa un texto usando IA.
        
        Args:
            user_input: Texto del usuario a procesar
            system_prompt: Prompt del sistema con instrucciones
            
        Returns:
            Texto procesado por la IA
        """
        ...


class AnthropicAIProvider:
    """
    Proveedor de IA que usa la API de Anthropic (Claude).
    
    Implementa la comunicación con Claude usando el patrón Strategy.
    """
    
    def __init__(
        self, 
        api_key: str, 
        model: str = "claude-sonnet-4-5-20250929",
        max_tokens: int = 4000
    ) -> None:
        """
        Inicializa el proveedor de IA de Anthropic.
        
        Args:
            api_key: API key de Anthropic
            model: Nombre del modelo a usar
            max_tokens: Máximo número de tokens en la respuesta
        """
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens
        self._client = anthropic.Anthropic(api_key=api_key)
    
    def process_text(
        self, 
        user_input: str, 
        system_prompt: str
    ) -> str:
        """
        Procesa un texto usando Claude de Anthropic.
        
        Args:
            user_input: Texto del usuario a procesar
            system_prompt: Prompt del sistema con instrucciones
            
        Returns:
            Texto procesado por Claude
            
        Raises:
            anthropic.APIError: Si hay un error en la API
        """
        try:
            message: Message = self._client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=system_prompt,
                messages=[
                    {
                        "role": "user",
                        "content": user_input
                    }
                ]
            )
            
            # Extraer el texto de la respuesta
            if message.content and len(message.content) > 0:
                return message.content[0].text
            
            return ""
            
        except anthropic.APIError as e:
            raise AIServiceError(
                f"Error al comunicarse con Anthropic API: {str(e)}"
            ) from e


class AIService:
    """
    Servicio principal de IA que coordina el procesamiento de texto.
    
    Actúa como una fachada para simplificar el uso de la IA.
    """
    
    def __init__(
        self, 
        ai_provider: AIStrategy,
        prompt_template: str,
        data_loader=None
    ) -> None:
        """
        Inicializa el servicio de IA.
        
        Args:
            ai_provider: Proveedor de IA a usar (Strategy)
            prompt_template: Plantilla de prompt con instrucciones
            data_loader: Cargador de datos para información dinámica
        """
        self._ai_provider = ai_provider
        self._prompt_template = prompt_template
        self._data_loader = data_loader
    
    def improve_description(self, description: str) -> str:
        """
        Mejora una descripción de tarea usando IA.
        
        Args:
            description: Descripción original a mejorar
            
        Returns:
            Descripción mejorada profesionalmente
            
        Raises:
            AIServiceError: Si hay un error al procesar
        """
        if not description or not description.strip():
            raise ValueError("La descripción no puede estar vacía")
        
        try:
            # Usar prompt dinámico si está disponible
            prompt = self._generate_dynamic_prompt()
            
            ai_response = self._ai_provider.process_text(
                user_input=description,
                system_prompt=prompt
            )
            
            # Intentar extraer solo la descripción del JSON
            parsed_data = self._parse_ai_response(ai_response)
            if parsed_data and "descripcion" in parsed_data:
                return parsed_data["descripcion"].strip()
            
            # Si no hay JSON válido, devolver la respuesta completa
            return ai_response.strip()
        
        except Exception as e:
            raise AIServiceError(
                f"Error al mejorar la descripción: {str(e)}"
            ) from e
    
    def process_description_with_classification(
        self, 
        description: str
    ) -> Dict[str, Any]:
        """
        Procesa una descripción y devuelve tanto la descripción mejorada
        como los datos de clasificación.
        
        Args:
            description: Descripción original a procesar
            
        Returns:
            Diccionario con descripción mejorada y datos de clasificación
            
        Raises:
            AIServiceError: Si hay un error al procesar
        """
        if not description or not description.strip():
            raise ValueError("La descripción no puede estar vacía")
        
        try:
            # Usar prompt dinámico si está disponible
            prompt = self._generate_dynamic_prompt()
            
            ai_response = self._ai_provider.process_text(
                user_input=description,
                system_prompt=prompt
            )
            
            # Parsear la respuesta JSON de la IA
            parsed_data = self._parse_ai_response(ai_response)
            
            if parsed_data:
                return {
                    "descripcion_corta": parsed_data.get("descripcion_corta", ""),
                    "descripcion": parsed_data.get("descripcion", description),
                    "clasificacion": parsed_data.get("clasificacion", ""),
                    "actividad": parsed_data.get("actividad", ""),
                    "proyecto": parsed_data.get("proyecto", ""),
                    "sistema": parsed_data.get("sistema", "")
                }
            
            # Si no se puede parsear, devolver estructura básica
            return {
                "descripcion_corta": "",
                "descripcion": ai_response.strip(),
                "clasificacion": "",
                "actividad": "",
                "proyecto": "",
                "sistema": ""
            }
        
        except Exception as e:
            raise AIServiceError(
                f"Error al procesar la descripción: {str(e)}"
            ) from e
    
    def _parse_ai_response(self, response: str) -> Dict[str, Any] | None:
        """
        Parsea la respuesta JSON de la IA.
        
        Args:
            response: Respuesta de la IA que puede contener JSON
            
        Returns:
            Diccionario con los datos parseados o None si no es JSON válido
        """
        try:
            # Intentar parsear toda la respuesta como JSON
            return json.loads(response.strip())
        
        except json.JSONDecodeError:
            # Buscar JSON dentro del texto
            json_match = re.search(
                r'\{[^}]*"descripcion[^"]*"[^}]*\}',
                response,
                re.DOTALL
            )
            
            if json_match:
                try:
                    return json.loads(json_match.group(0))
                except json.JSONDecodeError:
                    pass
        
        return None
    
    def _generate_dynamic_prompt(self) -> str:
        """
        Genera un prompt dinámico con los datos actuales disponibles.
        
        Returns:
            Prompt dinámico con las opciones válidas
        """
        if not self._data_loader:
            return self._prompt_template
        
        try:
            # Obtener datos actuales
            clasificaciones = self._data_loader.get_clasificaciones()
            proyectos = self._data_loader.get_proyecto_names()
            
            # Construir prompt dinámico
            prompt = """Tu rol es el de un experto en describir profesionalmente lo que el usuario te proporcione. Mejorarás el texto de manera profesional, con correcta ortografía y sintaxis gramatical.

Seleccionarás correctamente la clasificación, actividad, proyecto y sistema basándote ÚNICAMENTE en las siguientes opciones disponibles:

## CLASIFICACIONES Y ACTIVIDADES DISPONIBLES:
"""
            
            # Agregar clasificaciones y sus actividades
            for clasificacion, data in clasificaciones.items():
                prompt += f"\n### {clasificacion}:\n"
                actividades = data.get("Actividad", [])
                for actividad in actividades:
                    prompt += f"- {actividad}\n"
            
            # Agregar proyectos
            prompt += "\n## PROYECTOS DISPONIBLES:\n"
            for proyecto in proyectos:
                prompt += f'- "{proyecto}"\n'
            
            # Agregar sistemas (obtener del primer proyecto como ejemplo)
            if proyectos:
                sistemas = self._data_loader.get_sistemas_by_proyecto(proyectos[0])
                prompt += "\n## SISTEMAS DISPONIBLES (usar EXACTAMENTE como están escritos):\n"
                for sistema in sistemas:
                    prompt += f"- {sistema}\n"
            
            prompt += """
IMPORTANTE: 
1. Debes seleccionar SOLAMENTE de las opciones listadas arriba. NO inventes nuevos nombres.
2. La actividad debe corresponder a la clasificación seleccionada.
3. Selecciona el proyecto más apropiado de la lista.
4. Si no encuentras un sistema específico, usa "TO_NA-No aplica a ningun sistema".
5. Genera una descripción corta (máximo 2-3 líneas) que resuma la tarea principal.

El resultado lo entregarás en formato JSON: {"descripcion_corta": "resumen breve de 2-3 líneas de la tarea", "descripcion": "texto mejorado profesionalmente", "clasificacion": "opción válida de la lista", "actividad": "actividad válida de la clasificación", "proyecto": "proyecto exacto de la lista", "sistema": "sistema exacto de la lista o TO_NA si no aplica"}"""
            
            return prompt
            
        except Exception as e:
            # Si hay error, usar prompt original
            return self._prompt_template
    
    def process_with_context(
        self, 
        description: str,
        additional_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Procesa una descripción con contexto adicional.
        
        Args:
            description: Descripción a procesar
            additional_context: Contexto adicional (clasificaciones, proyectos)
            
        Returns:
            Diccionario con la descripción mejorada y contexto
        """
        improved_description = self.improve_description(description)
        
        return {
            "descripcion_original": description,
            "descripcion_mejorada": improved_description,
            "contexto": additional_context
        }


class AIServiceError(Exception):
    """
    Excepción personalizada para errores del servicio de IA.
    
    Permite capturar y manejar errores específicos del servicio.
    """
    pass


class AIServiceBuilder:
    """
    Builder para crear instancias configuradas del servicio de IA.
    
    Implementa el patrón Builder para facilitar la creación
    de servicios con diferentes configuraciones.
    """
    
    def __init__(self) -> None:
        """Inicializa el builder."""
        self._api_key: str | None = None
        self._model: str = "claude-sonnet-4-5-20250929"
        self._max_tokens: int = 4000
        self._prompt_template: str = ""
        self._data_loader = None
    
    def with_api_key(self, api_key: str) -> "AIServiceBuilder":
        """
        Configura la API key.
        
        Args:
            api_key: API key de Anthropic
            
        Returns:
            Self para encadenamiento
        """
        self._api_key = api_key
        return self
    
    def with_model(self, model: str) -> "AIServiceBuilder":
        """
        Configura el modelo a usar.
        
        Args:
            model: Nombre del modelo
            
        Returns:
            Self para encadenamiento
        """
        self._model = model
        return self
    
    def with_max_tokens(self, max_tokens: int) -> "AIServiceBuilder":
        """
        Configura el máximo de tokens.
        
        Args:
            max_tokens: Máximo número de tokens
            
        Returns:
            Self para encadenamiento
        """
        self._max_tokens = max_tokens
        return self
    
    def with_prompt_template(
        self, 
        prompt_template: str
    ) -> "AIServiceBuilder":
        """
        Configura la plantilla de prompt.
        
        Args:
            prompt_template: Plantilla de prompt
            
        Returns:
            Self para encadenamiento
        """
        self._prompt_template = prompt_template
        return self
    
    def with_data_loader(self, data_loader) -> "AIServiceBuilder":
        """
        Configura el cargador de datos.
        
        Args:
            data_loader: Instancia del cargador de datos
            
        Returns:
            Self para encadenamiento
        """
        self._data_loader = data_loader
        return self
    
    def build(self) -> AIService:
        """
        Construye el servicio de IA.
        
        Returns:
            Instancia configurada de AIService
            
        Raises:
            ValueError: Si falta configuración requerida
        """
        if not self._api_key:
            raise ValueError("API key es requerida")
        
        if not self._prompt_template:
            raise ValueError("Prompt template es requerido")
        
        provider = AnthropicAIProvider(
            api_key=self._api_key,
            model=self._model,
            max_tokens=self._max_tokens
        )
        
        return AIService(
            ai_provider=provider,
            prompt_template=self._prompt_template,
            data_loader=self._data_loader
        )
