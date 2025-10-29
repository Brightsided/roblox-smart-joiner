import customtkinter as ctk
import threading
import queue
from config import USER_TOKEN, CHANNEL_IDS
from ui_manager import UIManager
from discord_client import DiscordClientManager


class RobloxAutoJoiner:
    """Clase principal de la aplicación"""
    
    def __init__(self):
        self.root = ctk.CTk()
        self.notification_queue = queue.Queue()
        self.ui_manager = UIManager(self.root)
        self.discord_manager = None
        
        # Iniciar procesamiento de cola
        self._process_queue()
    
    def _process_queue(self):
        """Procesar notificaciones de la cola de forma segura en el hilo principal"""
        try:
            while True:
                # Intentar obtener notificación sin bloquear
                callback_type, data = self.notification_queue.get_nowait()
                
                if callback_type == "ready":
                    self.ui_manager.update_status(True)
                elif callback_type == "notification":
                    self.ui_manager.add_notification(data)
                elif callback_type == "log":
                    self.ui_manager.log(data)
                    
        except queue.Empty:
            pass
        finally:
            # Programar siguiente verificación (cada 100ms)
            self.root.after(100, self._process_queue)
    
    def _on_discord_ready(self):
        """Callback cuando Discord se conecta (thread-safe)"""
        self.notification_queue.put(("ready", None))
    
    def _on_notification_received(self, notification):
        """Callback cuando se recibe una notificación (thread-safe)"""
        self.notification_queue.put(("notification", notification))
    
    def _safe_log(self, message):
        """Log thread-safe"""
        self.notification_queue.put(("log", message))
    
    def _run_discord_client(self):
        """Ejecutar cliente de Discord en un hilo separado"""
        try:
            self.discord_manager = DiscordClientManager(
                token=USER_TOKEN,
                on_ready_callback=self._on_discord_ready,
                on_notification_callback=self._on_notification_received,
                log_callback=self._safe_log
            )
            self.discord_manager.run()
        except Exception as e:
            self._safe_log(f"❌ Error de conexión: {str(e)}")
            self.notification_queue.put(("ready", False))
    
    def start(self):
        """Iniciar la aplicación"""
        # Log inicial
        self.ui_manager.log("═" * 60)
        self.ui_manager.log("🎮 ROBLOX AUTO JOINER PRO - VERSIÓN MODULAR")
        self.ui_manager.log("═" * 60)
        self.ui_manager.log("⚙️ Iniciando sistema...")
        self.ui_manager.log(f"📡 Canales configurados: {len(CHANNEL_IDS)}")
        for idx, channel_id in enumerate(CHANNEL_IDS, 1):
            self.ui_manager.log(f"   Canal {idx}: {channel_id}")
        self.ui_manager.log("🔔 Notificaciones compactas: ACTIVADAS")
        self.ui_manager.log("🔊 Sonido de alertas: ACTIVADO")
        self.ui_manager.log("🎨 Tema: Modo Oscuro Profesional")
        self.ui_manager.log("═" * 60)
        
        # Iniciar cliente de Discord en un hilo separado
        client_thread = threading.Thread(target=self._run_discord_client, daemon=True)
        client_thread.start()
        
        # Iniciar loop principal de la interfaz
        self.root.mainloop()


# ==================== PUNTO DE ENTRADA ====================
if __name__ == "__main__":
    app = RobloxAutoJoiner()
    app.start()
