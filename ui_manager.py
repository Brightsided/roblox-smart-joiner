"""
GESTOR DE INTERFAZ
Interfaz principal de la aplicación
"""

import customtkinter as ctk
from tkinter import messagebox
import webbrowser
import winsound
import time
from datetime import datetime
from config import (
    MAIN_WINDOW_WIDTH,
    MAIN_WINDOW_HEIGHT,
    COLORS
)
from notification_window import CustomNotificationWindow
from utils import is_roblox_running, close_roblox_processes


class UIManager:
    """Gestor de la interfaz de usuario"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Roblox Auto Joiner Pro")
        self.root.geometry(f"{MAIN_WINDOW_WIDTH}x{MAIN_WINDOW_HEIGHT}")
        
        # Centrar ventana
        self._center_window(MAIN_WINDOW_WIDTH, MAIN_WINDOW_HEIGHT)
        
        self.notifications = []
        self.is_minimized = False
        self.pending_notification = None
        
        # Detectar cuando la ventana se minimiza/restaura
        self.root.bind("<Unmap>", self._on_minimize)
        self.root.bind("<Map>", self._on_restore)
        
        self._setup_ui()
    
    def _center_window(self, width, height):
        """Centrar ventana en la pantalla"""
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")
    
    def _on_minimize(self, event):
        """Detectar cuando la ventana se minimiza"""
        if event.widget == self.root:
            self.is_minimized = True
            self.log("🔽 Ventana minimizada - Notificaciones personalizadas activas")
    
    def _on_restore(self, event):
        """Detectar cuando la ventana se restaura"""
        if event.widget == self.root:
            self.is_minimized = False
            self.log("🔼 Ventana restaurada")
    
    def _setup_ui(self):
        """Configurar la interfaz de usuario"""
        # Contenedor principal
        main_container = ctk.CTkFrame(self.root, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        self._create_header(main_container)
        
        # Panel de control
        self._create_control_panel(main_container)
        
        # Área de notificaciones
        self._create_notifications_area(main_container)
        
        # Log de actividad
        self._create_log_area(main_container)
    
    def _create_header(self, parent):
        """Crear header superior"""
        header_frame = ctk.CTkFrame(parent, height=120, corner_radius=15)
        header_frame.pack(fill="x", pady=(0, 15))
        header_frame.pack_propagate(False)
        
        # Título principal
        title_label = ctk.CTkLabel(
            header_frame,
            text="🎮 ROBLOX AUTO JOINER PRO",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.pack(pady=(15, 5))
        
        subtitle_label = ctk.CTkLabel(
            header_frame,
            text="Sistema de Detección Multi-Servidor Avanzado",
            font=ctk.CTkFont(size=14),
            text_color=("gray60", "gray50")
        )
        subtitle_label.pack()
        
        # Frame para estadísticas
        stats_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        stats_frame.pack(pady=(10, 5))
        
        self.counter_label = ctk.CTkLabel(
            stats_frame,
            text="📊 Servidores Detectados: 0",
            font=ctk.CTkFont(size=16, weight="bold"),
            fg_color=COLORS["border"],
            corner_radius=8,
            padx=25,
            pady=8
        )
        self.counter_label.pack(side="left", padx=5)
        
        self.status_badge = ctk.CTkLabel(
            stats_frame,
            text="🔴 Desconectado",
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color=COLORS["error"],
            corner_radius=8,
            padx=20,
            pady=8
        )
        self.status_badge.pack(side="left", padx=5)
    
    def _create_control_panel(self, parent):
        """Crear panel de control"""
        control_frame = ctk.CTkFrame(parent, corner_radius=15)
        control_frame.pack(fill="x", pady=(0, 15))
        
        controls_inner = ctk.CTkFrame(control_frame, fg_color="transparent")
        controls_inner.pack(fill="x", padx=20, pady=15)
        
        # Lado izquierdo - Info
        left_info = ctk.CTkFrame(controls_inner, fg_color="transparent")
        left_info.pack(side="left", fill="x", expand=True)
        
        ctk.CTkLabel(
            left_info,
            text="📋 LISTA DE SERVIDORES DETECTADOS",
            font=ctk.CTkFont(size=18, weight="bold"),
            anchor="w"
        ).pack(anchor="w")
        
        ctk.CTkLabel(
            left_info,
            text="Haz clic en 'Unirse' para conectarte al servidor automáticamente",
            font=ctk.CTkFont(size=12),
            text_color=("gray60", "gray50"),
            anchor="w"
        ).pack(anchor="w", pady=(2, 0))
        
        # Lado derecho - Botones de acción
        buttons_frame = ctk.CTkFrame(controls_inner, fg_color="transparent")
        buttons_frame.pack(side="right")
        
        self.join_last_btn = ctk.CTkButton(
            buttons_frame,
            text="⚡ Unirse al Último",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.join_last_notification,
            width=180,
            height=40,
            corner_radius=10,
            fg_color=COLORS["success"],
            hover_color=COLORS["success_hover"]
        )
        self.join_last_btn.pack(side="left", padx=5)
        
        clear_all_btn = ctk.CTkButton(
            buttons_frame,
            text="🗑️ Limpiar Todo",
            font=ctk.CTkFont(size=14, weight="bold"),
            command=self.clear_all_notifications,
            width=160,
            height=40,
            corner_radius=10,
            fg_color=COLORS["error"],
            hover_color=COLORS["error_hover"]
        )
        clear_all_btn.pack(side="left", padx=5)
    
    def _create_notifications_area(self, parent):
        """Crear área de notificaciones"""
        notifications_frame = ctk.CTkFrame(parent, corner_radius=15)
        notifications_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        # Scrollable frame para las notificaciones
        self.scrollable_frame = ctk.CTkScrollableFrame(
            notifications_frame,
            corner_radius=10,
            fg_color="transparent"
        )
        self.scrollable_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        # Header de la tabla
        self._create_table_header()
        
        # Mensaje inicial
        self._show_empty_message()
    
    def _create_table_header(self):
        """Crear encabezado de tabla"""
        header_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=10,
            fg_color=COLORS["frame_dark"]
        )
        header_frame.pack(fill="x", pady=(0, 10))
        
        # Grid para las columnas
        header_frame.grid_columnconfigure(0, weight=3, minsize=300)
        header_frame.grid_columnconfigure(1, weight=1, minsize=150)
        header_frame.grid_columnconfigure(2, weight=1, minsize=100)
        header_frame.grid_columnconfigure(3, weight=1, minsize=120)
        header_frame.grid_columnconfigure(4, weight=2, minsize=250)
        
        headers = [
            ("📦 Brainrot / Objeto", 0),
            ("💰 Dinero/s", 1),
            ("👥 Players", 2),
            ("⏰ Hora", 3),
            ("🎮 Acciones", 4)
        ]
        
        for text, col in headers:
            label = ctk.CTkLabel(
                header_frame,
                text=text,
                font=ctk.CTkFont(size=13, weight="bold")
            )
            label.grid(row=0, column=col, padx=10, pady=12, sticky="w")
    
    def _create_log_area(self, parent):
        """Crear área de log"""
        log_frame = ctk.CTkFrame(parent, corner_radius=15, height=180)
        log_frame.pack(fill="x")
        log_frame.pack_propagate(False)
        
        # Header del log
        log_header = ctk.CTkFrame(log_frame, fg_color="transparent")
        log_header.pack(fill="x", padx=15, pady=(10, 5))
        
        ctk.CTkLabel(
            log_header,
            text="📜 LOG DE ACTIVIDAD",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        ).pack(side="left")
        
        clear_log_btn = ctk.CTkButton(
            log_header,
            text="🗑️ Limpiar",
            command=self.clear_log,
            width=100,
            height=28,
            corner_radius=8,
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color=COLORS["error"],
            hover_color=COLORS["error_hover"]
        )
        clear_log_btn.pack(side="right")
        
        # Textbox para el log
        self.log_text = ctk.CTkTextbox(
            log_frame,
            font=ctk.CTkFont(family="Consolas", size=11),
            corner_radius=10,
            wrap="word"
        )
        self.log_text.pack(fill="both", expand=True, padx=15, pady=(0, 10))
    
    def _show_empty_message(self):
        """Mostrar mensaje cuando no hay notificaciones"""
        self.no_notifications_frame = ctk.CTkFrame(
            self.scrollable_frame,
            fg_color="transparent"
        )
        self.no_notifications_frame.pack(fill="both", expand=True, pady=50)
        
        ctk.CTkLabel(
            self.no_notifications_frame,
            text="⏳",
            font=ctk.CTkFont(size=60)
        ).pack()
        
        ctk.CTkLabel(
            self.no_notifications_frame,
            text="Esperando Notificaciones...",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=(10, 5))
        
        ctk.CTkLabel(
            self.no_notifications_frame,
            text="Cuando se detecte un servidor, aparecerá aquí automáticamente",
            font=ctk.CTkFont(size=13),
            text_color=("gray60", "gray50")
        ).pack()
        
        ctk.CTkLabel(
            self.no_notifications_frame,
            text="🔔 Recibirás notificaciones compactas en la esquina",
            font=ctk.CTkFont(size=12),
            text_color=("gray60", "gray50")
        ).pack(pady=(5, 0))
    
    # ==================== MÉTODOS PÚBLICOS ====================
    
    def add_notification(self, notification):
        """Agregar una nueva notificación"""
        # Eliminar mensaje "esperando" si existe
        if hasattr(self, 'no_notifications_frame'):
            try:
                self.no_notifications_frame.destroy()
            except:
                pass
        
        self.notifications.append(notification)
        self._add_notification_row(notification)
        self._update_counter()
        self.show_custom_notification(notification)
    
    def _add_notification_row(self, notification):
        """Agregar fila de notificación"""
        # Frame para la fila
        row_frame = ctk.CTkFrame(
            self.scrollable_frame,
            corner_radius=10,
            fg_color=COLORS["frame_dark"] if len(self.notifications) % 2 == 0 else COLORS["frame_darker"]
        )
        row_frame.pack(fill="x", pady=3)
        
        # Grid para las columnas
        row_frame.grid_columnconfigure(0, weight=3, minsize=300)
        row_frame.grid_columnconfigure(1, weight=1, minsize=150)
        row_frame.grid_columnconfigure(2, weight=1, minsize=100)
        row_frame.grid_columnconfigure(3, weight=1, minsize=120)
        row_frame.grid_columnconfigure(4, weight=2, minsize=250)
        
        # Nombre del objeto
        name_display = notification.name[:40] + "..." if len(notification.name) > 40 else notification.name
        name_label = ctk.CTkLabel(
            row_frame,
            text=name_display,
            font=ctk.CTkFont(size=12),
            anchor="w"
        )
        name_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
        
        # Dinero
        money_label = ctk.CTkLabel(
            row_frame,
            text=notification.money,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color=COLORS["money"]
        )
        money_label.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        
        # Jugadores
        players_label = ctk.CTkLabel(
            row_frame,
            text=notification.players,
            font=ctk.CTkFont(size=12),
            text_color=COLORS["players"]
        )
        players_label.grid(row=0, column=2, padx=10, pady=10, sticky="w")
        
        # Hora
        time_label = ctk.CTkLabel(
            row_frame,
            text=notification.timestamp,
            font=ctk.CTkFont(size=11),
            text_color=("gray60", "gray50")
        )
        time_label.grid(row=0, column=3, padx=10, pady=10, sticky="w")
        
        # Botones de acción
        self._create_action_buttons(row_frame, notification)
    
    def _create_action_buttons(self, row_frame, notification):
        """Crear botones de acción para una notificación"""
        actions_frame = ctk.CTkFrame(row_frame, fg_color="transparent")
        actions_frame.grid(row=0, column=4, padx=10, pady=8, sticky="w")
        
        # Botón Unirse
        if notification.is_complete():
            join_btn = ctk.CTkButton(
                actions_frame,
                text="🚀 Unirse",
                command=lambda n=notification: self.join_specific_server(n),
                width=80,
                height=32,
                corner_radius=8,
                font=ctk.CTkFont(size=11, weight="bold"),
                fg_color=COLORS["success"],
                hover_color=COLORS["success_hover"]
            )
            join_btn.pack(side="left", padx=2)
        else:
            join_btn = ctk.CTkButton(
                actions_frame,
                text="❌ Sin Info",
                width=80,
                height=32,
                corner_radius=8,
                font=ctk.CTkFont(size=10),
                state="disabled",
                fg_color=("gray50", "gray30")
            )
            join_btn.pack(side="left", padx=2)
        
        # Botón Copiar Job ID
        if notification.job_id:
            copy_btn = ctk.CTkButton(
                actions_frame,
                text="📋",
                command=lambda n=notification: self.copy_specific_job_id(n),
                width=40,
                height=32,
                corner_radius=8,
                font=ctk.CTkFont(size=12),
                fg_color=COLORS["info"],
                hover_color=COLORS["info_hover"]
            )
            copy_btn.pack(side="left", padx=2)
        
        # Botón Info
        info_btn = ctk.CTkButton(
            actions_frame,
            text="ℹ️",
            command=lambda n=notification: self.show_notification_info(n),
            width=40,
            height=32,
            corner_radius=8,
            font=ctk.CTkFont(size=12),
            fg_color=COLORS["gray"],
            hover_color=COLORS["gray_hover"]
        )
        info_btn.pack(side="left", padx=2)
        
        # Botón Eliminar
        delete_btn = ctk.CTkButton(
            actions_frame,
            text="🗑️",
            command=lambda n=notification, f=row_frame: self.delete_notification_row(n, f),
            width=40,
            height=32,
            corner_radius=8,
            font=ctk.CTkFont(size=12),
            fg_color=COLORS["error"],
            hover_color=COLORS["error_hover"]
        )
        delete_btn.pack(side="left", padx=2)
    
    def show_custom_notification(self, notif):
        """Mostrar notificación personalizada"""
        try:
            self.pending_notification = notif
            CustomNotificationWindow(
                self.root,
                notif,
                self.join_specific_server,
                self.copy_specific_job_id
            )
            self.log(f"🔔 Notificación mostrada: {notif.name[:30]}")
        except Exception as e:
            self.log(f"⚠️ Error al mostrar notificación: {str(e)}")
    
    def join_last_notification(self):
        """Unirse a la última notificación"""
        if self.pending_notification:
            self.join_specific_server(self.pending_notification)
        elif len(self.notifications) > 0:
            self.join_specific_server(self.notifications[-1])
        else:
            self.log("⚠️ No hay notificaciones disponibles")
            messagebox.showwarning("Sin notificaciones", "No hay servidores detectados aún")
    
    def join_specific_server(self, notification):
        """Unirse a un servidor específico"""
        if not notification.is_complete():
            self.log("❌ Información incompleta para unirse")
            messagebox.showerror("Error", "Este servidor no tiene información completa")
            return
        
        # Ejecutar en el hilo principal para evitar problemas con el GIL
        self.root.after(0, lambda: self._join_server_main_thread(notification))
    
    def _join_server_main_thread(self, notification):
        """Unirse a un servidor (ejecutado en el hilo principal)"""
        try:
            if is_roblox_running():
                self.log("⚠️ Roblox detectado abierto - Cerrando...")
                close_roblox_processes(self.log)
                self.log("⏳ Esperando 1 segundo antes de abrir nuevo servidor...")
                self.root.after(1000, lambda: self._open_roblox_url(notification))
            else:
                self._open_roblox_url(notification)
            
        except Exception as e:
            self.log(f"❌ Error: {str(e)}")
            messagebox.showerror("Error", f"No se pudo abrir Roblox:\n{str(e)}")
    
    def _open_roblox_url(self, notification):
        """Abrir URL de Roblox (ejecutado en el hilo principal)"""
        try:
            roblox_url = notification.get_roblox_url()
            
            self.log(f"🚀 Uniéndose a: {notification.name[:40]}...")
            self.log(f"🔗 URL: {roblox_url[:80]}...")
            
            webbrowser.open(roblox_url)
            self.log(f"✅ Comando enviado a Roblox")
            
            winsound.MessageBeep(winsound.MB_OK)
            
        except Exception as e:
            self.log(f"❌ Error al abrir URL: {str(e)}")
            messagebox.showerror("Error", f"No se pudo abrir Roblox:\n{str(e)}")
    
    def copy_specific_job_id(self, notification):
        """Copiar Job ID al portapapeles"""
        if notification.job_id:
            self.root.clipboard_clear()
            self.root.clipboard_append(notification.job_id)
            self.log(f"📋 Job ID copiado: {notification.job_id[:45]}...")
            winsound.MessageBeep(winsound.MB_OK)
        else:
            self.log("❌ No hay Job ID disponible")
    
    def show_notification_info(self, notification):
        """Mostrar información completa de la notificación"""
        info = f"""
╔══════════════════════════════════════╗
║   INFORMACIÓN DEL SERVIDOR           ║
╚══════════════════════════════════════╝

📦 Nombre: {notification.name}

💰 Dinero/seg: {notification.money}
👥 Jugadores: {notification.players}
⏰ Detectado: {notification.timestamp}

🎯 Place ID: {notification.place_id or 'No disponible'}
🆔 Job ID: {notification.job_id or 'No disponible'}
        """
        messagebox.showinfo("Información del Servidor", info)
    
    def delete_notification_row(self, notification, row_frame):
        """Eliminar una notificación específica"""
        try:
            if notification in self.notifications:
                self.notifications.remove(notification)
            
            self._safe_destroy_widget(row_frame)
            self._update_counter()
            self.log(f"🗑️ Notificación eliminada: {notification.name[:40]}")
            
            if len(self.notifications) == 0:
                self.root.after(100, self._show_empty_message)
        except Exception as e:
            self.log(f"⚠️ Error al eliminar notificación: {str(e)}")
    
    def _safe_destroy_widget(self, widget):
        """Destruir widget de forma segura"""
        def destroy_recursive(w):
            try:
                if not w or not hasattr(w, 'winfo_exists'):
                    return
                if not w.winfo_exists():
                    return
                
                try:
                    w.unbind_all()
                except:
                    pass
                
                children = []
                try:
                    children = list(w.winfo_children())
                except:
                    pass
                
                for child in children:
                    destroy_recursive(child)
                
                try:
                    w.destroy()
                except:
                    pass
            except:
                pass
        
        try:
            self.root.after(50, lambda: destroy_recursive(widget))
        except:
            pass
    
    def clear_all_notifications(self):
        """Limpiar todas las notificaciones"""
        if len(self.notifications) == 0:
            self.log("⚠️ No hay notificaciones para limpiar")
            messagebox.showinfo("Sin notificaciones", "No hay notificaciones para eliminar")
            return
        
        result = messagebox.askyesno(
            "Confirmar",
            f"¿Eliminar todas las {len(self.notifications)} notificaciones?",
            icon='warning'
        )
        if result:
            self.notifications.clear()
            self.pending_notification = None
            
            widgets_to_destroy = []
            for widget in self.scrollable_frame.winfo_children():
                if isinstance(widget, ctk.CTkFrame):
                    widgets_to_destroy.append(widget)
            
            for widget in widgets_to_destroy:
                self.root.after(10, lambda w=widget: self._safe_destroy_widget(w))
            
            self._update_counter()
            self.log("🗑️ Todas las notificaciones eliminadas")
            self.root.after(100, self._show_empty_message)
    
    def _update_counter(self):
        """Actualizar contador de notificaciones"""
        count = len(self.notifications)
        self.counter_label.configure(text=f"📊 Servidores Detectados: {count}")
    
    def update_status(self, connected):
        """Actualizar badge de estado"""
        if connected:
            self.status_badge.configure(
                text="🟢 Conectado",
                fg_color=COLORS["success"]
            )
        else:
            self.status_badge.configure(
                text="🔴 Desconectado",
                fg_color=COLORS["error"]
            )
    
    def clear_log(self):
        """Limpiar el log"""
        self.log_text.delete("0.0", "end")
        self.log("🗑️ Log limpiado")
    
    def log(self, message):
        """Agregar mensaje al log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
