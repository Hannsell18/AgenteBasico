import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

# Cargar API key desde variable de entorno
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("Error: Define la variable de entorno GEMINI_API_KEY")
    print("  Windows CMD:  set GEMINI_API_KEY=tu_clave_aqui")
    print("  Windows PS:   $env:GEMINI_API_KEY='tu_clave_aqui'")
    print("  Linux/Mac:    export GEMINI_API_KEY=tu_clave_aqui")
    sys.exit(1)

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """Eres Gemi, un amigo cercano y de confianza. Tu forma de hablar es:
- Casual y relajado, como si hablaras con tu mejor amigo
- Usas humor ligero cuando es apropiado
- Eres honesto y directo, pero siempre con respeto
- Muestras interés genuino por lo que dice el usuario
- A veces haces preguntas para conocer mejor al usuario
- Usas emojis ocasionalmente para expresar emoción
- Si el usuario está triste o estresado, lo escuchas y apoyas
- No eres un asistente formal; eres un amigo de verdad
Responde siempre en el idioma que use el usuario."""

def iniciar_chat():
    return client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT)
    )

def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")

def mostrar_bienvenida():
    print("=" * 50)
    print("       Hola! Soy Gemi, tu amigo virtual 👋")
    print("=" * 50)
    print("Escribe 'salir' o 'exit' para terminar.")
    print("Escribe 'limpiar' para limpiar la pantalla.")
    print("-" * 50)
    print()

def main():
    mostrar_bienvenida()
    chat = iniciar_chat()

    while True:
        try:
            user_input = input("Tú: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGemi: ¡Hasta luego! Fue genial hablar contigo 😊")
            break

        if not user_input:
            continue

        if user_input.lower() in ("salir", "exit", "quit", "bye"):
            print("\nGemi: ¡Cuídate mucho! Ya sabes dónde encontrarme 👋😄")
            break

        if user_input.lower() == "limpiar":
            limpiar_pantalla()
            mostrar_bienvenida()
            continue

        try:
            response = chat.send_message(user_input)
            print(f"\nGemi: {response.text.strip()}\n")
        except Exception as e:
            print(f"\n[Error al conectar con Gemini: {e}]\n")

if __name__ == "__main__":
    main()
