# 🎮 Roblox Auto Joiner - Multi Server

## ✨ Características Nuevas

### 🎨 Diseño Moderno
- Interfaz completamente rediseñada con colores Discord
- Tipografía Segoe UI para mejor legibilidad
- Efectos hover en las filas de servidores
- Botones con estilo flat moderno
- Mejor organización visual

### 🔔 Notificaciones de Windows
- **Notificación automática** cuando se detecta un nuevo brainrot
- **Sonido de alerta** incluido
- Solo se activa cuando la ventana está **minimizada**
- Muestra información del servidor en la notificación
- Duración de 10 segundos

### ⚡ Nuevas Funcionalidades
- **Botón "Unirse al Último"**: Únete rápidamente al servidor más reciente
- **Detección de ventana minimizada**: El programa sabe cuándo estás viendo la ventana
- **Sonidos de confirmación**: Feedback auditivo para acciones importantes
- **Timestamps en el log**: Cada mensaje tiene su hora exacta
- **Mejor manejo de errores**: Mensajes más claros

## 📦 Instalación

```bash
# Desinstalar discord.py si está instalado
pip uninstall discord.py

# Instalar dependencias
pip install discord.py-self
pip install plyer
pip install pillow
```

## ⚙️ Configuración

1. Abre `joiner.py`
2. Reemplaza `TU-TOKEN-AQUI` con tu token de Discord
3. Verifica que `CHANNEL_ID` sea correcto

```python
USER_TOKEN = "tu_token_aqui"
CHANNEL_ID = 1420821708121702411
```

## 🚀 Uso

1. Ejecuta el programa:
```bash
python joiner.py
```

2. **Minimiza la ventana** para recibir notificaciones de Windows

3. Cuando se detecte un nuevo brainrot:
   - 🔊 Sonará una alerta
   - 📢 Aparecerá una notificación de Windows
   - 📋 Se agregará a la lista de servidores

4. Haz clic en **"Unirse al Último"** o en el botón **"🚀 Unirse"** de cualquier servidor

## 🎯 Funciones de los Botones

| Botón | Función |
|-------|---------|
| 🚀 Unirse | Abre Roblox y te conecta al servidor |
| 📋 | Copia el Job ID al portapapeles |
| ℹ️ | Muestra información completa del servidor |
| 🗑️ | Elimina esa notificación |
| ⚡ Unirse al Último | Te conecta al servidor más reciente |
| 🗑️ Limpiar Todo | Elimina todas las notificaciones |

## 🔊 Sonidos

El programa reproduce sonidos en estas situaciones:
- ✅ Nueva notificación detectada (ventana minimizada)
- ✅ Unirse a servidor exitoso
- ✅ Job ID copiado
- ✅ Nueva notificación (ventana visible - sonido suave)

## 💡 Consejos

1. **Minimiza la ventana** mientras juegas para recibir alertas
2. Usa **"Unirse al Último"** para conectarte rápidamente
3. El **log** muestra toda la actividad con timestamps
4. Las notificaciones se guardan hasta que las elimines
5. Puedes ver información completa con el botón **ℹ️**

## 🎨 Colores del Estado

- 🟢 Verde: Conectado correctamente
- 🔴 Rojo: Desconectado o error
- 🟡 Amarillo: Advertencia

## ⚠️ Solución de Problemas

### No recibo notificaciones de Windows
- Verifica que las notificaciones estén habilitadas en Windows
- Asegúrate de que la ventana esté minimizada
- Revisa el log para ver si hay errores

### No suena el audio
- Verifica el volumen de Windows
- Asegúrate de que los sonidos del sistema estén activos

### Error de conexión
- Verifica tu token de Discord
- Comprueba tu conexión a internet
- Revisa que el CHANNEL_ID sea correcto

## 📝 Notas

- El programa usa tu cuenta de Discord (user token)
- Las notificaciones solo aparecen cuando la ventana está minimizada
- Los sonidos son del sistema de Windows
- Toda la información se guarda en memoria (no en disco)

## 🔒 Seguridad

- **NUNCA** compartas tu token de Discord
- Mantén el archivo `joiner.py` privado
- No subas tu token a GitHub o servicios públicos

---

**Desarrollado con ❤️ para la comunidad de Roblox**
