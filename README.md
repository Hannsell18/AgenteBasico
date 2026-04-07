# Gemi — Asistente Virtual de Conversación con IA

Aplicación de chat en consola que utiliza la API de Gemini (Google) para mantener conversaciones naturales con un asistente virtual de inteligencia artificial.

## Características

- Conversación natural en lenguaje humano a través de la consola
- Memoria de contexto dentro de la sesión (historial de mensajes)
- Personalidad amigable, con humor y empatía
- Responde en el idioma del usuario
- API key protegida mediante variable de entorno

## Requisitos

- Python 3.9+
- Cuenta en [Google AI Studio](https://aistudio.google.com/) (gratuita)
- API Key de Gemini

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/gemini-amigo-chat.git
cd gemini-amigo-chat

# 2. Instalar dependencias
pip install -r requirements.txt
```

## Configuración

Obtenga su API Key gratuita en [Google AI Studio](https://aistudio.google.com/apikey) y créela en un archivo `.env` en la raíz del proyecto:

```env
GEMINI_API_KEY=su_clave_aqui
```

La aplicación carga automáticamente este archivo mediante `python-dotenv`.

> **Importante:** No incluya la API key directamente en el código fuente ni suba el archivo `.env` a repositorios públicos. Asegúrese de que `.env` esté en su `.gitignore`.

## Uso

```bash
python chat.py
```

### Comandos disponibles

| Comando | Acción |
|---------|--------|
| `salir` / `exit` | Finalizar el chat |
| `limpiar` | Limpiar la pantalla |
| `Ctrl+C` | Salir forzado |

### Ejemplo de sesión

```
==================================================
       Hola! Soy Gemi, su asistente virtual 👋
==================================================
Escriba 'salir' o 'exit' para terminar.
--------------------------------------------------

Usuario: ¿Cómo estás hoy?

Gemi: ¡Muy bien, gracias por preguntar! ¿En qué puedo ayudarle?
```

## Estructura del proyecto

```
gemini-amigo-chat/
├── chat.py           # Script principal
├── requirements.txt  # Dependencias
├── .gitignore        # Archivos ignorados por Git
└── README.md         # Este archivo
```

## Cómo funciona

1. Se configura un **system prompt** que define la personalidad del asistente
2. Se utiliza `start_chat()` del SDK de Gemini para mantener el historial de la conversación
3. Cada mensaje del usuario se envía mediante `chat.send_message()` y la respuesta se muestra en consola
4. El modelo mantiene el contexto de toda la sesión activa

## Tecnologías

- [Google Gemini API](https://ai.google.dev/) — modelo `gemini-2.5-flash`
- [google-genai](https://pypi.org/project/google-genai/) — SDK oficial de Python
- [python-dotenv](https://pypi.org/project/python-dotenv/) — carga de variables de entorno desde `.env`

## Licencia

MIT
