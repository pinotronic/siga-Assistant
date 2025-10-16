"""
Widgets personalizados para SIGA Assistant.

Este módulo contiene componentes de UI reutilizables y personalizados.

Principios aplicados:
- Claridad: Componentes con propósito claro
- Modularidad: Widgets reutilizables
- Evolución: Fácil extender con nuevos componentes
"""

import customtkinter as ctk
from typing import Callable, List, Optional


class LabeledTextBox(ctk.CTkFrame):
    """
    Widget que combina una etiqueta con un cuadro de texto.
    
    Proporciona una interfaz consistente para campos de entrada.
    """
    
    def __init__(
        self,
        master: any,
        label_text: str,
        height: int = 200,
        **kwargs
    ) -> None:
        """
        Inicializa el widget.
        
        Args:
            master: Widget padre
            label_text: Texto de la etiqueta
            height: Altura del cuadro de texto
            **kwargs: Argumentos adicionales para CTkFrame
        """
        super().__init__(master, **kwargs)
        
        # Etiqueta
        self.label = ctk.CTkLabel(
            self,
            text=label_text,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.label.pack(anchor="w", padx=5, pady=(5, 0))
        
        # Cuadro de texto
        self.textbox = ctk.CTkTextbox(
            self,
            height=height,
            font=ctk.CTkFont(size=12)
        )
        self.textbox.pack(fill="both", expand=True, padx=5, pady=5)
    
    def get_text(self) -> str:
        """
        Obtiene el texto del cuadro.
        
        Returns:
            Texto actual del cuadro
        """
        return self.textbox.get("1.0", "end-1c")
    
    def set_text(self, text: str) -> None:
        """
        Establece el texto del cuadro.
        
        Args:
            text: Texto a establecer
        """
        self.textbox.delete("1.0", "end")
        self.textbox.insert("1.0", text)
    
    def clear(self) -> None:
        """Limpia el contenido del cuadro de texto."""
        self.textbox.delete("1.0", "end")
    
    def set_readonly(self, readonly: bool = True) -> None:
        """
        Hace el cuadro de solo lectura o editable.
        
        Args:
            readonly: True para solo lectura, False para editable
        """
        state = "disabled" if readonly else "normal"
        self.textbox.configure(state=state)


class LabeledComboBox(ctk.CTkFrame):
    """
    Widget que combina una etiqueta con un combobox.
    
    Proporciona una interfaz consistente para campos de selección.
    """
    
    def __init__(
        self,
        master: any,
        label_text: str,
        values: List[str] = None,
        command: Optional[Callable] = None,
        **kwargs
    ) -> None:
        """
        Inicializa el widget.
        
        Args:
            master: Widget padre
            label_text: Texto de la etiqueta
            values: Lista de valores para el combobox
            command: Función a ejecutar al cambiar selección
            **kwargs: Argumentos adicionales para CTkFrame
        """
        super().__init__(master, **kwargs)
        
        # Configurar grid
        self.grid_columnconfigure(0, weight=1)
        
        # Etiqueta
        self.label = ctk.CTkLabel(
            self,
            text=label_text,
            font=ctk.CTkFont(size=12)
        )
        self.label.grid(
            row=0, 
            column=0, 
            sticky="w", 
            padx=5, 
            pady=(5, 0)
        )
        
        # Combobox
        self.combobox = ctk.CTkComboBox(
            self,
            values=values or [],
            command=command,
            font=ctk.CTkFont(size=12)
        )
        self.combobox.grid(
            row=1, 
            column=0, 
            sticky="ew", 
            padx=5, 
            pady=(0, 5)
        )
    
    def get_value(self) -> str:
        """
        Obtiene el valor seleccionado.
        
        Returns:
            Valor actual del combobox
        """
        return self.combobox.get()
    
    def set_value(self, value: str) -> None:
        """
        Establece el valor del combobox.
        
        Args:
            value: Valor a establecer
        """
        self.combobox.set(value)
    
    def update_values(self, values: List[str]) -> None:
        """
        Actualiza los valores disponibles del combobox.
        
        Args:
            values: Nueva lista de valores
        """
        current_value = self.get_value()
        self.combobox.configure(values=values)
        
        # Mantener valor actual si sigue siendo válido
        if current_value in values:
            self.set_value(current_value)
        elif values:
            self.set_value(values[0])
        else:
            self.set_value("")
    
    def clear(self) -> None:
        """Limpia la selección del combobox."""
        self.set_value("")


class ButtonPanel(ctk.CTkFrame):
    """
    Panel con botones de acción.
    
    Proporciona una disposición consistente de botones.
    """
    
    def __init__(
        self,
        master: any,
        **kwargs
    ) -> None:
        """
        Inicializa el panel de botones.
        
        Args:
            master: Widget padre
            **kwargs: Argumentos adicionales para CTkFrame
        """
        super().__init__(master, fg_color="transparent", **kwargs)
    
    def add_button(
        self,
        text: str,
        command: Callable,
        **kwargs
    ) -> ctk.CTkButton:
        """
        Agrega un botón al panel.
        
        Args:
            text: Texto del botón
            command: Función a ejecutar al hacer clic
            **kwargs: Argumentos adicionales para el botón
            
        Returns:
            Botón creado
        """
        button = ctk.CTkButton(
            self,
            text=text,
            command=command,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40,
            **kwargs
        )
        button.pack(side="right", padx=10, pady=10)
        return button


class ProgressIndicator(ctk.CTkFrame):
    """
    Indicador de progreso con mensaje.
    
    Muestra feedback visual durante operaciones largas.
    """
    
    def __init__(
        self,
        master: any,
        **kwargs
    ) -> None:
        """
        Inicializa el indicador de progreso.
        
        Args:
            master: Widget padre
            **kwargs: Argumentos adicionales para CTkFrame
        """
        super().__init__(master, **kwargs)
        
        # Barra de progreso
        self.progressbar = ctk.CTkProgressBar(self)
        self.progressbar.pack(fill="x", padx=20, pady=(10, 5))
        self.progressbar.set(0)
        
        # Etiqueta de estado
        self.status_label = ctk.CTkLabel(
            self,
            text="",
            font=ctk.CTkFont(size=11)
        )
        self.status_label.pack(padx=20, pady=(0, 10))
        
        # Ocultar inicialmente
        self.grid_forget()
    
    def show(self, message: str = "Procesando...") -> None:
        """
        Muestra el indicador con un mensaje.
        
        Args:
            message: Mensaje a mostrar
        """
        self.status_label.configure(text=message)
        self.progressbar.set(0)
        self.progressbar.start()
        # Usar grid para compatibilidad con el contenedor padre
        self.grid(sticky="ew", pady=10)
    
    def hide(self) -> None:
        """Oculta el indicador de progreso."""
        self.progressbar.stop()
        self.grid_forget()
    
    def update_message(self, message: str) -> None:
        """
        Actualiza el mensaje del indicador.
        
        Args:
            message: Nuevo mensaje
        """
        self.status_label.configure(text=message)
