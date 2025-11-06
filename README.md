# Monitos-Y-el-admin
# Asistente STICH22 - Versión Web

Versión web del asistente virtual STICH22 que se ejecuta en un servidor local usando Flask.

## 🚀 Características

- ✅ Interfaz web moderna y responsive
- ✅ Reconocimiento de voz usando Web Speech API
- ✅ Texto a voz usando Speech Synthesis API
- ✅ Todas las funcionalidades del asistente original
- ✅ Comunicación en tiempo real con AJAX
- ✅ Diseño moderno y atractivo

## 📋 Requisitos

- Python 3.x
- Flask (ya instalado en el entorno virtual)
- Todas las dependencias del proyecto original

## 🏃 Ejecutar el Servidor

### Opción 1: Usando el script batch (Windows)
```bash
ejecutar_web.bat
```

### Opción 2: Manualmente
```bash
# Activar entorno virtual
venv\Scripts\activate

# Ejecutar servidor
python asis_web.py
```

El servidor se iniciará en: **http://localhost:5000**

## 🌐 Uso

1. Abre tu navegador web
2. Ve a: `http://localhost:5000`
3. Haz clic en "Iniciar Asistente"
4. Escribe comandos o usa el micrófono para hablar

## 🎤 Comandos Disponibles

Los mismos comandos que la versión de escritorio:

- **"buscar en wikipedia [tema]"** - Busca información en Wikipedia
- **"buscar en google [término]"** - Busca en Google
- **"excel"** - Abre el archivo Excel
- **"escuchar música"** - Reproduce música aleatoria
- **"dame el tiempo"** - Muestra fecha y hora
- **"reproduce [canción] en youtube"** - Reproduce en YouTube
- **"los objetivos"** - Lee los objetivos
- **"charla"** - Lee la charla
- **"chiste"** - Cuenta un chiste
- **"lista de alumnos"** - Muestra lista de alumnos
- **"llamar asistencia"** - Inicia llamada de asistencia
- **"datos del curso"** - Lee datos del curso
- **"traduce el texto"** - Traduce texto en inglés

## 📁 Estructura de Archivos

```
Parte 01/
├── asis_web.py          # Servidor Flask principal
├── templates/
│   └── index.html       # Interfaz web
├── static/
│   ├── style.css        # Estilos CSS
│   └── script.js        # JavaScript del cliente
└── ejecutar_web.bat     # Script para ejecutar fácilmente
```

## 🔧 Características Técnicas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Reconocimiento de Voz**: Web Speech API (navegador)
- **Texto a Voz**: Speech Synthesis API (navegador)
- **Base de Datos**: SQLite (misma que la versión desktop)

## ⚠️ Notas Importantes

1. **Reconocimiento de Voz**: Requiere un navegador moderno que soporte Web Speech API (Chrome, Edge, Safari)
2. **Archivos Locales**: Los archivos de música, Excel, etc. se abrirán según la configuración del sistema
3. **Puerto**: El servidor se ejecuta en el puerto 5000 por defecto. Si está ocupado, modifica `asis_web.py`

## 🐛 Solución de Problemas

### El servidor no inicia
- Verifica que Flask esté instalado: `pip install flask`
- Verifica que el puerto 5000 no esté en uso

### El reconocimiento de voz no funciona
- Usa un navegador moderno (Chrome, Edge, Safari)
- Permite el acceso al micrófono cuando el navegador lo solicite
- Verifica que el micrófono esté funcionando

### Error al abrir archivos
- Los archivos se abren según la configuración del sistema operativo
- Verifica que los archivos existan en las rutas correctas

## 📝 Diferencias con la Versión Desktop

- **Reconocimiento de Voz**: Usa Web Speech API en lugar de SpeechRecognition (Python)
- **Texto a Voz**: Usa Speech Synthesis API del navegador en lugar de pyttsx3
- **Interfaz**: Interfaz web moderna en lugar de Tkinter
- **Acceso**: Disponible desde cualquier navegador en la misma red local

## 🔒 Seguridad

Esta versión está diseñada para uso local. Para uso en red, considera:
- Implementar autenticación
- Usar HTTPS
- Validar y sanitizar todas las entradas

## 📞 Soporte

Para problemas o preguntas, revisa el código original en `asis.py` o consulta la documentación de Flask.

---

**Proyecto de Innovación 2022 - SENATI**

