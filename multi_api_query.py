# multi_api_query.py
import os
import requests
from groq import Groq
import cohere

def query_groq(prompt):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return "Error: GROQ_API_KEY environment variable not set."
    
    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def query_ollama(prompt):
    API_URL = "http://localhost:11434/api/generate"
    MODEL_NAME = "llama2"
    
    try:
        payload = {
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.7
            }
        }
        
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()
        
        result_json = response.json()
        return result_json.get("response", "")
    except requests.exceptions.ConnectionError:
        return f"Error: Could not connect to Ollama. Make sure Ollama is running at {API_URL}."
    except Exception as e:
        return f"Error: {str(e)}"

def query_huggingface(prompt):
    api_key = os.getenv("HUGGINGFACE_API_KEY")
    if not api_key:
        return "Error: HUGGINGFACE_API_KEY environment variable not set."
        
    MODEL_ID = "HuggingFaceH4/zephyr-7b-beta"
    API_URL = f"https://api-inference.huggingface.co/models/{MODEL_ID}"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    try:
        payload = {
            "inputs": prompt,
            "parameters": {
                "max_new_tokens": 500,
                "temperature": 0.7,
                "return_full_text": False
            }
        }
        
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        
        result_json = response.json()
        if isinstance(result_json, list) and len(result_json) > 0:
            return result_json[0].get("generated_text", "")
        elif "error" in result_json:
            return f"API Error: {result_json['error']}"
        else:
            return str(result_json)
            
    except Exception as e:
        return f"Error: {str(e)}"

def query_cohere(prompt):
    api_key = os.getenv("COHERE_API_KEY")
    if not api_key:
        return "Error: COHERE_API_KEY environment variable not set."
        
    try:
        client = cohere.Client(api_key=api_key)
        response = client.chat(
            message=prompt,
            model="command-r-08-2024",
            temperature=0.7,
            max_tokens=500
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    while True:
        print("\n" + "="*40)
        print("          MULTI-API QUERY TOOL")
        print("="*40)
        print("1. Groq (Llama 3)")
        print("2. Ollama (Local Llama 2)")
        print("3. Hugging Face (Mistral 7B)")
        print("4. Cohere (Command R 08-2024)")
        print("0. Exit")
        print("="*40)
        
        choice = input("Select an AI provider (0-4): ")
        
        if choice == '0':
            print("Exiting program. Goodbye!")
            break
            
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Please select 0, 1, 2, 3, or 4.")
            continue
            
        prompt = input("\nEnter your prompt: ")
        if not prompt.strip():
            print("Prompt cannot be empty!")
            continue
            
        print("\nQuerying API...")
        
        if choice == '1':
            print("Selected Provider: Groq")
            result = query_groq(prompt)
        elif choice == '2':
            print("Selected Provider: Ollama")
            result = query_ollama(prompt)
        elif choice == '3':
            print("Selected Provider: Hugging Face")
            result = query_huggingface(prompt)
        elif choice == '4':
            print("Selected Provider: Cohere")
            result = query_cohere(prompt)
            
        print("\n" + "-"*40)
        print("RESPONSE:")
        print("-"*40)
        print(result)
        print("-"*40)

if __name__ == "__main__":
    main()
