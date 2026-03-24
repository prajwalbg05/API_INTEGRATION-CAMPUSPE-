import os
from dotenv import load_dotenv

load_dotenv()

# ---------------- GROQ ----------------
from groq import Groq
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def query_groq(prompt):
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Groq Error: {str(e)}"


# ---------------- GEMINI ----------------
from google import genai
gemini_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def query_gemini(prompt):
    try:
        response = gemini_client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Gemini Error: {str(e)}"


# ---------------- COHERE ----------------
import cohere
cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))

def query_cohere(prompt):
    try:
        response = cohere_client.chat(
            model="command-r-plus-08-2024",
            message=prompt
        )
        return response.text
    except Exception as e:
        return f"Cohere Error: {str(e)}"


# ---------------- HUGGING FACE ----------------
from huggingface_hub import InferenceClient
hf_client = InferenceClient(
    model="google/flan-t5-small",
    token=os.getenv("HUGGINGFACE_API_KEY"),
    provider="hf-inference"
)

def query_huggingface(prompt):
    try:
        return hf_client.text_generation(prompt, max_new_tokens=100)
    except Exception as e:
        return f"HuggingFace Error: {str(e)}"


# ---------------- OLLAMA ----------------
import requests

def query_ollama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )
        return response.json()["response"]
    except Exception as e:
        return f"Ollama Error: {str(e)}"


# ---------------- MAIN ----------------
def main():
    print("\n========= MULTI AI QUERY SYSTEM =========\n")
    print("1. Groq")
    print("2. Gemini")
    print("3. Cohere")
    print("4. Hugging Face")
    print("5. Ollama")

    choice = input("\nSelect API (1-5): ")
    prompt = input("\nEnter your prompt: ")

    print("\nProcessing...\n")

    if choice == "1":
        print(query_groq(prompt))
    elif choice == "2":
        print(query_gemini(prompt))
    elif choice == "3":
        print(query_cohere(prompt))
    elif choice == "4":
        print(query_huggingface(prompt))
    elif choice == "5":
        print(query_ollama(prompt))
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()