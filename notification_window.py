"""
VENTANA DE NOTIFICACIÓN
Ventana emergente personalizada para mostrar notificaciones
"""

import customtkinter as ctk
import winsound
from config import (
    NOTIFICATION_WINDOW_WIDTH,
    NOTIFICATION_WINDOW_HEIGHT,
    NOTIFICATION_AUTO_CLOSE_TIME,
    NOTIFICATION_OFFSET_Y,
    COLORS
)


class CustomNotificationWindow:
    """Ventana de notificación personalizada con botones de acción"""
    
    # Variable de clase para rastrear posiciones de notificaciones
    active_notifications = []
    
    def __init__(self, parent, notification, on_join_callback, on_copy_callback):
        self.notification = notification
        self.on_join_callback = on_join_callback
        self.on_copy_callback = on_copy_callback
        self.closed = False
        
        # Crear ventana toplevel
        self.window = ctk.CTkToplevel(parent)
        self.window.title("Brainrot")
        
        # Calcular posición para apilar notificaciones
        screen_width = self.window.winfo_screenwidth()
        screen_height = self.window.winfo_screenheight()
        
        # Posición base (esquina inferior derecha)
        base_x = screen_width - NOTIFICATION_WINDOW_WIDTH - 20
        base_y = screen_height - NOTIFICATION_WINDOW_HEIGHT - 80
        
        # Calcular offset basado en notificaciones activas
        offset = len(CustomNotificationWindow.active_notifications) * (NOTIFICATION_WINDOW_HEIGHT + NOTIFICATION_OFFSET_Y)
        y = base_y - offset
        
        # Si la notificación se sale de la pantalla, reiniciar posición
        if y < 50:
            y = base_y
            # Limpiar lista de notificaciones activas
            CustomNotificationWindow.active_notifications = []
        
        self.window.geometry(f"{NOTIFICATION_WINDOW_WIDTH}x{NOTIFICATION_WINDOW_HEIGHT}+{base_x}+{y}")
        
        # Agregar esta ventana a la lista de activas
        CustomNotificationWindow.active_notifications.append(self)
        
        # Configurar ventana para NO robar el foco
        self.window.attributes('-topmost', False)
        self.window.resizable(False, False)
        self.window.attributes('-toolwindow', True)
        self.window.overrideredirect(True)  # Sin borde de ventana
        
        # Evitar que la ventana tome el foco
        try:
            self.window.attributes('-alpha', 0.95)
        except:
            pass
        
        # Prevenir el error de DPI scaling
        self.window.withdraw()
        self.window.update()
        self.window.deiconify()
        
        # Crear interfaz
        self._create_ui()
        
        # Auto-cerrar después del tiempo configurado
        self.window.after(NOTIFICATION_AUTO_CLOSE_TIME, self.close)
        
        # Reproducir sonido
        self._play_sound()
    
    def _create_ui(self):
        """Crear la interfaz de la notificación"""
        # Frame principal compacto
        main_frame = ctk.CTkFrame(
            self.window, 
            corner_radius=10, 
            border_width=2, 
            border_color=COLORS["border"],
            fg_color=COLORS["frame_dark"]
        )
        main_frame.pack(fill="both", expand=True, padx=3, pady=3)
        
        # Contenedor horizontal
        content_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        content_frame.pack(fill="both", expand=True, padx=8, pady=8)
        
        # Lado izquierdo - Info
        info_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        info_frame.pack(side="left", fill="both", expand=True)
        
        # Nombre del brainrot (compacto)
        name_display = self.notification.name[:25] + "..." if len(self.notification.name) > 25 else self.notification.name
        ctk.CTkLabel(
            info_frame,
            text=name_display,
            font=ctk.CTkFont(size=11, weight="bold"),
            anchor="w"
        ).pack(anchor="w")
        
        # Dinero (compacto)
        ctk.CTkLabel(
            info_frame,
            text=f"💰 {self.notification.money}",
            font=ctk.CTkFont(size=10),
            text_color=COLORS["money"],
            anchor="w"
        ).pack(anchor="w", pady=(2, 0))
        
        # Lado derecho - Botón
        button_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        button_frame.pack(side="right", padx=(5, 0))
        
        # Botón Unirse compacto
        join_btn = ctk.CTkButton(
            button_frame,
            text="🚀 Unirse",
            command=self.on_join,
            width=80,
            height=50,
            corner_radius=8,
            font=ctk.CTkFont(size=11, weight="bold"),
            fg_color=COLORS["success"],
            hover_color=COLORS["success_hover"]
        )
        join_btn.pack()
    
    def _play_sound(self):
        """Reproducir sonido de notificación"""
        try:
            winsound.MessageBeep(winsound.MB_ICONASTERISK)
        except:
            pass
    
    def on_join(self):
        """Callback para unirse al servidor"""
        if not self.closed:
            self.on_join_callback(self.notification)
            self.close()
    
    def on_copy(self):
        """Callback para copiar Job ID"""
        if not self.closed:
            self.on_copy_callback(self.notification)
    
    def close(self):
        """Cerrar ventana"""
        if not self.closed:
            self.closed = True
            try:
                # Remover de la lista de notificaciones activas
                if self in CustomNotificationWindow.active_notifications:
                    CustomNotificationWindow.active_notifications.remove(self)
                self.window.destroy()
            except:
                pass
