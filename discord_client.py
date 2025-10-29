"""
CLIENTE DE DISCORD
Lógica de conexión a Discord y procesamiento de mensajes
"""

import discord
from datetime import datetime
from config import CHANNEL_IDS, BRAINROT_KEYWORDS
from models import Notification
from utils import (
    extract_name,
    extract_money,
    extract_players,
    extract_job_id,
    extract_place_id
)


class DiscordClientManager:
    """Gestor del cliente de Discord"""
    
    def __init__(self, token, on_ready_callback, on_notification_callback, log_callback):
        self.token = token
        self.on_ready_callback = on_ready_callback
        self.on_notification_callback = on_notification_callback
        self.log_callback = log_callback
        self.client = None
    
    def setup_client(self):
        """Configurar el cliente de Discord"""
        self.client = discord.Client(
            chunk_guilds_at_startup=False,
            guild_subscriptions=False,
            fetch_offline_members=False
        )
        
        @self.client.event
        async def on_ready():
            self.log_callback("═" * 60)
            self.log_callback(f"✅ Conectado: {self.client.user.name}#{self.client.user.discriminator}")
            self.log_callback(f"📡 Monitoreando {len(CHANNEL_IDS)} canales")
            
            for channel_id in CHANNEL_IDS:
                try:
                    channel = self.client.get_channel(channel_id)
                    if channel:
                        self.log_callback(f"📺 Canal: #{channel.name} (ID: {channel_id})")
                        if hasattr(channel, 'guild'):
                            self.log_callback(f"   🏰 Servidor: {channel.guild.name}")
                except Exception as e:
                    self.log_callback(f"⚠️ Error al obtener canal {channel_id}: {str(e)}")
            
            self.log_callback("═" * 60)
            self.log_callback("⏳ Esperando notificaciones...")
            self.log_callback("🔔 Notificaciones compactas activas")
            self.log_callback("═" * 60)
            
            # Llamar callback de ready
            self.on_ready_callback()
        
        @self.client.event
        async def on_message(message):
            if message.channel.id not in CHANNEL_IDS:
                return
            
            if self._is_brainrot_message(message):
                self.log_callback(f"🔔 ¡Nueva notificación detectada en canal {message.channel.id}!")
                notification = self._process_message(message)
                if notification:
                    self.on_notification_callback(notification)
    
    def _is_brainrot_message(self, message):
        """Verificar si el mensaje es una notificación de brainrot"""
        # Si es de un webhook, probablemente es una notificación
        if message.webhook_id:
            return True
        
        # Verificar embeds
        if message.embeds:
            for embed in message.embeds:
                embed_text = ""
                if embed.title:
                    embed_text += embed.title.lower()
                if embed.description:
                    embed_text += embed.description.lower()
                
                for field in embed.fields:
                    embed_text += field.name.lower() + field.value.lower()
                
                if any(word in embed_text for word in BRAINROT_KEYWORDS):
                    return True
        
        return False
    
    def _process_message(self, message):
        """Procesar mensaje de Discord y extraer información"""
        try:
            name = "Objeto Detectado"
            money = "No disponible"
            players = "No disponible"
            
            # Recopilar todo el texto del mensaje
            all_text = message.content
            
            if message.embeds:
                embed = message.embeds[0]
                name = embed.title or name
                
                if embed.description:
                    all_text += "\n" + embed.description
                
                for field in embed.fields:
                    field_name_lower = field.name.lower()
                    field_value = field.value
                    
                    all_text += f"\n{field.name}\n{field_value}"
                    
                    # Extraer información de los campos
                    if "money" in field_name_lower:
                        money = field_value
                    elif "player" in field_name_lower:
                        players = field_value
                    elif "name" in field_name_lower:
                        name = field_value
            
            # Extraer información usando utilidades
            if name == "Objeto Detectado" or "Brainrot" in name:
                name = extract_name(all_text, name)
            
            if money == "No disponible":
                money = extract_money(all_text, money)
            
            if players == "No disponible":
                players = extract_players(all_text, players)
            
            job_id = extract_job_id(all_text)
            place_id = extract_place_id(all_text)
            
            # Log de debug
            self.log_callback(f"🔍 DEBUG - Place ID: {place_id}")
            self.log_callback(f"🔍 DEBUG - Job ID: {job_id}")
            
            # Crear notificación
            timestamp = datetime.now().strftime("%H:%M:%S")
            notification = Notification(name, money, players, place_id, job_id, timestamp)
            
            # Log de resultado
            status = "✅ Completa" if notification.is_complete() else "⚠️ Incompleta"
            self.log_callback(f"✓ {name[:30]} | {money} | {players} | {status}")
            
            return notification
            
        except Exception as e:
            self.log_callback(f"❌ Error al procesar mensaje: {str(e)}")
            return None
    
    def run(self):
        """Ejecutar el cliente de Discord"""
        try:
            self.setup_client()
            self.client.run(self.token)
        except Exception as e:
            self.log_callback(f"❌ Error de conexión: {str(e)}")
            raise
