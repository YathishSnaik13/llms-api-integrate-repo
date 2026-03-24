# ollama_example.py
import ollama

MODEL_NAME = "llama2" # Replace with your downloaded model, e.g., llama3, mistral

def query_api(prompt):
    """Query the local Ollama API with a prompt using the official Python library"""
    try:
        # Use the generate endpoint from the ollama python library
        response = ollama.generate(
            model=MODEL_NAME,
            prompt=prompt,
            stream=False,
            options={
                "temperature": 0.7
            }
        )
        return response['response']
        
    except Exception as e:
        return f"Error connecting to Ollama: {str(e)}\nMake sure the Ollama app is running locally and the model '{MODEL_NAME}' is pulled (e.g., `ollama pull {MODEL_NAME}`)."

# Main execution
if __name__ == "__main__":
    print(f"Note: Ensure you have Ollama installed, running, and the '{MODEL_NAME}' model pulled.")
    user_prompt = input("Enter your prompt for Ollama: ")
    print(f"Querying local Ollama API using the '{MODEL_NAME}' model...")
    result = query_api(user_prompt)
    print("\nResponse:")
    print(result)
