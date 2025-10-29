"""
UTILIDADES
Funciones auxiliares para Roblox, regex y validaciones
"""

import re
import psutil
import time
from config import ROBLOX_PROCESSES, ROBLOX_CLOSE_WAIT_TIME


# ==================== FUNCIONES DE ROBLOX ====================

def is_roblox_running():
    """Verificar si Roblox está ejecutándose"""
    try:
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'] in ROBLOX_PROCESSES:
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass
        return False
    except Exception as e:
        print(f"⚠️ Error al verificar Roblox: {str(e)}")
        return False


def close_roblox_processes(log_callback=None):
    """Cerrar todos los procesos de Roblox"""
    closed_count = 0
    
    try:
        for proc in psutil.process_iter(['name']):
            try:
                if proc.info['name'] in ROBLOX_PROCESSES:
                    proc.kill()
                    closed_count += 1
                    if log_callback:
                        log_callback(f"��� Cerrando proceso: {proc.info['name']}")
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        
        if closed_count > 0:
            if log_callback:
                log_callback(f"✅ {closed_count} proceso(s) de Roblox cerrado(s)")
            time.sleep(ROBLOX_CLOSE_WAIT_TIME)
            return True
        else:
            if log_callback:
                log_callback("ℹ️ No se detectaron procesos de Roblox abiertos")
            return False
            
    except Exception as e:
        if log_callback:
            log_callback(f"⚠️ Error al cerrar Roblox: {str(e)}")
        return False


# ==================== FUNCIONES DE PARSEO ====================

def extract_name(text, default="Objeto Detectado"):
    """Extraer nombre del brainrot del texto"""
    name_match = re.search(r'Name[:\s]*\n*([^\n]+)', text, re.IGNORECASE)
    if name_match:
        extracted = name_match.group(1).strip()
        if len(extracted) > 3:
            return extracted
    return default


def extract_money(text, default="No disponible"):
    """Extraer dinero por segundo del texto"""
    money_match = re.search(r'Money per sec[:\s]*\n*([^\n]+)', text, re.IGNORECASE)
    if money_match:
        return money_match.group(1).strip()
    return default


def extract_players(text, default="No disponible"):
    """Extraer número de jugadores del texto"""
    players_match = re.search(r'Players[:\s]*\n*([^\n]+)', text, re.IGNORECASE)
    if players_match:
        return players_match.group(1).strip()
    return default


def extract_job_id(text):
    """Extraer Job ID del texto"""
    job_match = re.search(r'([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})', text, re.IGNORECASE)
    if job_match:
        return job_match.group(1)
    return None


def extract_place_id(text):
    """Extraer Place ID del texto usando múltiples patrones"""
    # Patrón 1: TeleportToPlaceInstance(placeId, jobId)
    place_match = re.search(r'TeleportToPlaceInstance\((\d+)', text, re.IGNORECASE)
    if place_match:
        return place_match.group(1)
    
    # Patrón 2: Place ID: 123456789
    place_match = re.search(r'Place\s*ID[:\s]*(\d+)', text, re.IGNORECASE)
    if place_match:
        return place_match.group(1)
    
    # Patrón 3: placeId=123456789
    place_match = re.search(r'placeId[=:\s]+(\d+)', text, re.IGNORECASE)
    if place_match:
        return place_match.group(1)
    
    # Patrón 4: Cualquier número largo (12+ dígitos) que podría ser Place ID
    place_match = re.search(r'\b(\d{12,})\b', text)
    if place_match:
        return place_match.group(1)
    
    return None


# ==================== FUNCIONES DE VALIDACIÓN ====================

def validate_token(token):
    """Validar formato básico del token de Discord"""
    if not token or token == "YOUR-TOKEN":
        return False
    # Los tokens de Discord suelen tener al menos 50 caracteres
    return len(token) > 50


def validate_channel_id(channel_id):
    """Validar que el ID del canal sea un número válido"""
    try:
        return isinstance(channel_id, int) and channel_id > 0
    except:
        return False
