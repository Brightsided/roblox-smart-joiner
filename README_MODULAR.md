# 🎮 Roblox Auto Joiner Pro - Versión Modular

Sistema de detección automática de servidores de Roblox con interfaz moderna y notificaciones personalizadas.

## 📁 Estructura del Proyecto

```
Auto joiner/
├── config.py              # Configuración centralizada
├── models.py              # Clase Notification
├── notification_window.py # Ventana de notificación emergente
├── discord_client.py      # Lógica de Discord y parseo de mensajes
├── ui_manager.py          # Interfaz principal de usuario
├── utils.py               # Utilidades (Roblox, regex, validaciones)
├── main.py                # Punto de entrada de la aplicación
├── a.py                   # Versión monolítica original (backup)
└── README_MODULAR.md      # Este archivo
```

## 📦 Descripción de Módulos

### `config.py`
Configuración centralizada de la aplicación:
- Token de Discord
- IDs de canales a monitorear
- Configuración de ventanas y notificaciones
- Colores y temas
- Constantes del sistema

### `models.py`
Modelos de datos:
- **Notification**: Clase que representa una notificación de servidor
  - Propiedades: name, money, players, place_id, job_id, timestamp
  - Métodos: `is_complete()`, `get_roblox_url()`

### `utils.py`
Funciones auxiliares:
- **Roblox**: `is_roblox_running()`, `close_roblox_processes()`
- **Parseo**: `extract_name()`, `extract_money()`, `extract_players()`, `extract_job_id()`, `extract_place_id()`
- **Validación**: `validate_token()`, `validate_channel_id()`

### `notification_window.py`
Ventana de notificación emergente:
- **CustomNotificationWindow**: Ventana compacta que aparece en la esquina
  - Auto-posicionamiento
  - Auto-cierre después de 5 segundos
  - Botones de acción (Unirse)
  - Sonido de alerta

### `discord_client.py`
Cliente de Discord:
- **DiscordClientManager**: Gestor del cliente de Discord
  - Conexión y autenticación
  - Monitoreo de canales
  - Detección de mensajes de brainrot
  - Parseo y extracción de información
  - Callbacks para eventos

### `ui_manager.py`
Interfaz principal:
- **UIManager**: Gestor de la interfaz de usuario
  - Ventana principal
  - Lista de notificaciones
  - Botones de acción
  - Log de actividad
  - Gestión de estado

### `main.py`
Punto de entrada:
- **RobloxAutoJoiner**: Clase principal que coordina todos los módulos
  - Inicialización de componentes
  - Gestión de hilos
  - Coordinación entre UI y Discord

## 🚀 Instalación

```bash
# Desinstalar discord.py si está instalado
pip uninstall discord.py

# Instalar dependencias
pip install discord.py-self
pip install customtkinter
pip install plyer
pip install pillow
pip install psutil
```

## ⚙️ Configuración

1. Edita `config.py` y configura tu token de Discord:
```python
USER_TOKEN = "TU-TOKEN-AQUI"
```

2. Configura los canales a monitorear:
```python
CHANNEL_IDS = [
    1420821708121702411,  # Canal 1
    1420821538336411659   # Canal 2
]
```

## 🎯 Uso

```bash
python main.py
```

## ✨ Características

- ✅ **Modular**: Código organizado en módulos independientes
- ✅ **Mantenible**: Fácil de modificar y extender
- ✅ **Escalable**: Arquitectura preparada para crecer
- ✅ **Documentado**: Código comentado y documentado
- ✅ **Profesional**: Siguiendo mejores prácticas de Python

## 🔧 Ventajas de la Versión Modular

### Antes (a.py - 800+ líneas)
- ❌ Todo en un solo archivo
- ❌ Difícil de mantener
- ❌ Difícil de testear
- ❌ Código acoplado

### Ahora (Modular)
- ✅ Separación de responsabilidades
- ✅ Fácil de mantener y modificar
- ✅ Fácil de testear cada módulo
- ✅ Código desacoplado y reutilizable
- ✅ Mejor organización

## 📝 Ejemplo de Extensión

### Agregar un nuevo tipo de notificación:

1. **Modifica `models.py`**:
```python
class CustomNotification(Notification):
    def __init__(self, *args, custom_field, **kwargs):
        super().__init__(*args, **kwargs)
        self.custom_field = custom_field
```

2. **Modifica `utils.py`**:
```python
def extract_custom_field(text):
    # Tu lógica aquí
    pass
```

3. **Modifica `discord_client.py`**:
```python
# Usa la nueva función de extracción
custom_field = extract_custom_field(all_text)
```

## 🐛 Debugging

Cada módulo tiene su propia responsabilidad, facilitando el debugging:

- **Problemas de UI**: Revisa `ui_manager.py`
- **Problemas de Discord**: Revisa `discord_client.py`
- **Problemas de parseo**: Revisa `utils.py`
- **Problemas de configuración**: Revisa `config.py`

## 📊 Flujo de Datos

```
Discord → discord_client.py → models.py → ui_manager.py → Usuario
                ↓
            utils.py (parseo)
                ↓
        notification_window.py (alerta)
```

## 🎨 Personalización

### Cambiar colores:
Edita `config.py` en la sección `COLORS`

### Cambiar tiempo de notificaciones:
Edita `config.py`:
```python
NOTIFICATION_AUTO_CLOSE_TIME = 5000  # milisegundos
```

### Agregar más canales:
Edita `config.py`:
```python
CHANNEL_IDS = [
    123456789,
    987654321,
    # Agrega más aquí
]
```

## 📄 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📞 Soporte

Si encuentras algún problema o tienes sugerencias, por favor abre un issue en el repositorio.

---

**Nota**: El archivo `a.py` se mantiene como backup de la versión monolítica original.
