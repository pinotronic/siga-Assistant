"""
Ventana principal de SIGA Assistant.

Este módulo contiene la interfaz gráfica principal de la aplicación.

Principios aplicados:
- Claridad: Interfaz intuitiva y clara
- Modularidad: Separación de componentes
- Evolución: Fácil modificar y extender
"""

import customtkinter as ctk
import threading
from typing import Callable
from tkinter import messagebox

from ui.components.custom_widgets import (
    LabeledTextBox,
    LabeledComboBox,
    ButtonPanel,
    ProgressIndicator
)
from services.ai_service import AIService
from services.classification_service import ClassificationService
from config.data_loader import DataLoader


class MainWindow(ctk.CTk):
    """
    Ventana principal de la aplicación SIGA Assistant.
    
    Coordina la interacción entre la UI y los servicios.
    """
    
    def __init__(
        self,
        title: str,
        ai_service: AIService,
        classification_service: ClassificationService,
        data_loader: DataLoader
    ) -> None:
        """
        Inicializa la ventana principal.
        
        Args:
            title: Título de la ventana
            ai_service: Servicio de IA
            classification_service: Servicio de clasificación
            data_loader: Cargador de datos
        """
        super().__init__()
        
        # Servicios
        self._ai_service = ai_service
        self._classification_service = classification_service
        self._data_loader = data_loader
        
        # Configuración de la ventana
        self.title(title)
        self.geometry("900x800")
        
        # Configurar tema
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Configurar grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Crear componentes
        self._create_header()
        self._create_main_content()
        self._create_footer()
        
        # Inicializar datos
        self._initialize_data()
    
    def _create_header(self) -> None:
        """Crea el encabezado de la aplicación."""
        header_frame = ctk.CTkFrame(self, corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        
        title_label = ctk.CTkLabel(
            header_frame,
            text="SIGA Assistant",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=20)
    
    def _create_main_content(self) -> None:
        """Crea el contenido principal de la ventana."""
        # Frame principal con scroll
        main_frame = ctk.CTkFrame(self)
        main_frame.grid(
            row=1, 
            column=0, 
            sticky="nsew", 
            padx=20, 
            pady=(0, 10)
        )
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Campo de descripción corta
        self.short_description_box = LabeledTextBox(
            main_frame,
            label_text="Descripción Corta:",
            height=50
        )
        self.short_description_box.grid(
            row=0, 
            column=0, 
            sticky="ew", 
            padx=10, 
            pady=10
        )
        
        # Campo de descripción detallada
        self.description_box = LabeledTextBox(
            main_frame,
            label_text="Descripción Detallada de la Tarea:",
            height=150
        )
        self.description_box.grid(
            row=1, 
            column=0, 
            sticky="ew", 
            padx=10, 
            pady=(0, 10)
        )
        
        # Indicador de progreso
        self.progress_indicator = ProgressIndicator(main_frame)
        self.progress_indicator.grid(row=2, column=0, sticky="ew", padx=10)
        
        # Frame para los comboboxes
        selectors_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        selectors_frame.grid(
            row=3, 
            column=0, 
            sticky="ew", 
            padx=10, 
            pady=10
        )
        selectors_frame.grid_columnconfigure(0, weight=1)
        selectors_frame.grid_columnconfigure(1, weight=1)
        
        # Clasificación
        self.clasificacion_combo = LabeledComboBox(
            selectors_frame,
            label_text="Clasificación:",
            command=self._on_clasificacion_changed
        )
        self.clasificacion_combo.grid(
            row=0, 
            column=0, 
            sticky="ew", 
            padx=5, 
            pady=5
        )
        
        # Actividad
        self.actividad_combo = LabeledComboBox(
            selectors_frame,
            label_text="Actividad:"
        )
        self.actividad_combo.grid(
            row=0, 
            column=1, 
            sticky="ew", 
            padx=5, 
            pady=5
        )
        
        # Proyecto
        self.proyecto_combo = LabeledComboBox(
            selectors_frame,
            label_text="Proyecto:",
            command=self._on_proyecto_changed
        )
        self.proyecto_combo.grid(
            row=1, 
            column=0, 
            sticky="ew", 
            padx=5, 
            pady=5
        )
        
        # Sistema
        self.sistema_combo = LabeledComboBox(
            selectors_frame,
            label_text="Sistema:"
        )
        self.sistema_combo.grid(
            row=1, 
            column=1, 
            sticky="ew", 
            padx=5, 
            pady=5
        )
    
    def _create_footer(self) -> None:
        """Crea el pie de página con botones."""
        button_panel = ButtonPanel(self)
        button_panel.grid(
            row=2, 
            column=0, 
            sticky="ew", 
            padx=20, 
            pady=(0, 20)
        )
        
        # Botón Salir
        button_panel.add_button(
            text="Salir",
            command=self._on_exit,
            fg_color="#DC3545",
            hover_color="#C82333"
        )
        
        # Botón Procesar
        button_panel.add_button(
            text="Procesar",
            command=self._on_process,
            fg_color="#28A745",
            hover_color="#218838"
        )
    
    def _initialize_data(self) -> None:
        """Inicializa los datos de los comboboxes."""
        # Cargar clasificaciones
        clasificaciones = self._data_loader.get_clasificacion_names()
        self.clasificacion_combo.update_values(clasificaciones)
        
        # Cargar proyectos
        proyectos = self._data_loader.get_proyecto_names()
        self.proyecto_combo.update_values(proyectos)
    
    def _on_clasificacion_changed(self, clasificacion: str) -> None:
        """
        Maneja el cambio de clasificación.
        
        Args:
            clasificacion: Nueva clasificación seleccionada
        """
        # Actualizar actividades según la clasificación
        actividades = self._data_loader.get_actividades_by_clasificacion(
            clasificacion
        )
        self.actividad_combo.update_values(actividades)
    
    def _on_proyecto_changed(self, proyecto: str) -> None:
        """
        Maneja el cambio de proyecto.
        
        Args:
            proyecto: Nuevo proyecto seleccionado
        """
        # Actualizar sistemas según el proyecto
        sistemas = self._data_loader.get_sistemas_by_proyecto(proyecto)
        self.sistema_combo.update_values(sistemas)
    
    def _on_process(self) -> None:
        """Maneja el evento de procesamiento."""
        description = self.description_box.get_text().strip()
        
        if not description:
            messagebox.showwarning(
                "Advertencia",
                "Por favor, ingrese una descripción de la tarea."
            )
            return
        
        # Deshabilitar botón procesar
        self._set_processing_state(True)
        
        # Procesar en un hilo separado para no bloquear la UI
        thread = threading.Thread(
            target=self._process_description,
            args=(description,),
            daemon=True
        )
        thread.start()
    
    def _process_description(self, description: str) -> None:
        """
        Procesa la descripción en un hilo separado.
        
        Args:
            description: Descripción a procesar
        """
        try:
            # Mostrar indicador de progreso
            self.after(0, lambda: self.progress_indicator.show(
                "Procesando descripción con IA..."
            ))
            
            # Procesar descripción con IA y obtener clasificación
            ai_result = self._ai_service.process_description_with_classification(
                description
            )
            
            # Actualizar mensaje de progreso
            self.after(0, lambda: self.progress_indicator.update_message(
                "Aplicando clasificación automática..."
            ))
            
            # Crear objeto de clasificación con los datos de la IA
            from services.classification_service import ClassificationResult
            classification = ClassificationResult(
                clasificacion=ai_result.get("clasificacion", ""),
                actividad=ai_result.get("actividad", ""),
                proyecto=ai_result.get("proyecto", ""),
                sistema=ai_result.get("sistema", "")
            )
            
            # Actualizar UI en el hilo principal
            self.after(0, lambda: self._update_results(
                ai_result.get("descripcion_corta", ""),
                ai_result.get("descripcion", description),
                classification
            ))
            
        except Exception as e:
            self.after(0, lambda: self._handle_error(str(e)))
        
        finally:
            # Ocultar indicador y habilitar botón
            self.after(0, lambda: self.progress_indicator.hide())
            self.after(0, lambda: self._set_processing_state(False))
    
    def _update_results(
        self, 
        short_description: str,
        improved_description: str,
        classification: any
    ) -> None:
        """
        Actualiza la UI con los resultados.
        
        Args:
            short_description: Descripción corta
            improved_description: Descripción mejorada
            classification: Resultado de clasificación
        """
        # Actualizar descripción corta
        if short_description:
            self.short_description_box.set_text(short_description)
        
        # Actualizar descripción detallada
        self.description_box.set_text(improved_description)
        
        # Actualizar clasificación
        if classification.clasificacion:
            self.clasificacion_combo.set_value(classification.clasificacion)
            # Trigger para actualizar actividades
            self._on_clasificacion_changed(classification.clasificacion)
        
        if classification.actividad:
            self.actividad_combo.set_value(classification.actividad)
        
        # Actualizar proyecto
        if classification.proyecto:
            self.proyecto_combo.set_value(classification.proyecto)
            # Trigger para actualizar sistemas
            self._on_proyecto_changed(classification.proyecto)
        
        if classification.sistema:
            self.sistema_combo.set_value(classification.sistema)
        
        messagebox.showinfo(
            "Éxito",
            "Descripción procesada y clasificada correctamente."
        )
    
    def _handle_error(self, error_message: str) -> None:
        """
        Maneja errores durante el procesamiento.
        
        Args:
            error_message: Mensaje de error
        """
        messagebox.showerror(
            "Error",
            f"Error al procesar la descripción:\n{error_message}"
        )
    
    def _set_processing_state(self, processing: bool) -> None:
        """
        Establece el estado de procesamiento de la UI.
        
        Args:
            processing: True si está procesando, False si no
        """
        # Aquí podríamos deshabilitar/habilitar botones si fuera necesario
        pass
    
    def _on_exit(self) -> None:
        """Maneja el evento de salida."""
        if messagebox.askyesno(
            "Confirmar salida",
            "¿Está seguro que desea salir?"
        ):
            self.quit()
    
    def run(self) -> None:
        """Inicia el loop principal de la aplicación."""
        self.mainloop()
