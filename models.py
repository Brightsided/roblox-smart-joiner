"""
MODELOS DE DATOS
Clases para representar las entidades del sistema
"""

class Notification:
    """Clase para representar una notificación de servidor"""
    
    def __init__(self, name, money, players, place_id, job_id, timestamp):
        self.name = name
        self.money = money
        self.players = players
        self.place_id = place_id
        self.job_id = job_id
        self.timestamp = timestamp
    
    def __repr__(self):
        return f"Notification(name={self.name[:20]}..., money={self.money}, players={self.players})"
    
    def is_complete(self):
        """Verifica si la notificación tiene toda la información necesaria"""
        return bool(self.place_id and self.job_id)
    
    def get_roblox_url(self):
        """Genera la URL de Roblox para unirse al servidor"""
        if not self.is_complete():
            return None
        return f"roblox://experiences/start?placeId={self.place_id}&gameInstanceId={self.job_id}"
