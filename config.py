"""
CONFIGURACIÓN CENTRALIZADA
Todas las constantes y configuraciones del proyecto
"""

import customtkinter as ctk

# ==================== CONFIGURACIÓN DE DISCORD ====================
USER_TOKEN = "TU-TOKEN-AQUI"
# Lista de canales a monitorear
CHANNEL_IDS = [
    1430459403034955786,  # +100M
    1430459323716337795   # +10M
]

# ==================== CONFIGURACIÓN DE CUSTOMTKINTER ====================
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==================== CONFIGURACIÓN DE VENTANAS ====================
MAIN_WINDOW_WIDTH = 1300
MAIN_WINDOW_HEIGHT = 850

NOTIFICATION_WINDOW_WIDTH = 350
NOTIFICATION_WINDOW_HEIGHT = 70

# ==================== CONFIGURACIÓN DE NOTIFICACIONES ====================
NOTIFICATION_AUTO_CLOSE_TIME = 5000  # milisegundos
NOTIFICATION_OFFSET_Y = 10  # píxeles entre notificaciones

# ==================== CONFIGURACIÓN DE ROBLOX ====================
ROBLOX_PROCESSES = ["RobloxPlayerBeta.exe", "RobloxPlayer.exe", "Roblox.exe"]
ROBLOX_CLOSE_WAIT_TIME = 1  # segundos

# ==================== PALABRAS CLAVE PARA DETECCIÓN ====================
BRAINROT_KEYWORDS = ["job id", "money", "player", "join", "brainrot"]

# ==================== COLORES ====================
COLORS = {
    "success": ("#2e7d32", "#1b5e20"),
    "success_hover": ("#388e3c", "#2e7d32"),
    "error": ("#d32f2f", "#b71c1c"),
    "error_hover": ("#e53935", "#c62828"),
    "info": ("#1976d2", "#1565c0"),
    "info_hover": ("#2196f3", "#1976d2"),
    "gray": ("#757575", "#616161"),
    "gray_hover": ("#9e9e9e", "#757575"),
    "money": ("#4caf50", "#66bb6a"),
    "players": ("#ff9800", "#ffa726"),
    "border": ("#3b8ed0", "#1f6aa5"),
    "frame_dark": ("#2b2b2b", "#1a1a1a"),
    "frame_darker": ("#252525", "#151515"),
}
