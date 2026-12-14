import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


def generate_text_gemini() -> str:
    # Inicializa o cliente Gemini corretamente
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents="Explique porque Python é a melhor linguagem de programação para IA.",
            config=types.GenerateContentConfig(
                system_instruction="Você é um especialista em Python."
            ),
        )
        print(response.text)
        return response.text
    except Exception as e:
        print(f"Erro ao chamar Gemini API: {e}")


if __name__ == "__main__":
    generate_text_gemini()