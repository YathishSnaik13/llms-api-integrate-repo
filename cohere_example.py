# cohere_example.py
import os
import cohere

# Configure API
api_key = os.getenv("COHERE_API_KEY")
if not api_key:
    print("Error: COHERE_API_KEY environment variable not set.")
    print("Please set it using: set COHERE_API_KEY=your_key or in powershell $env:COHERE_API_KEY=\"your_key\"")
    exit(1)

client = cohere.Client(api_key=api_key)

def query_api(prompt):
    """Query the Cohere API with a prompt"""
    try:
        response = client.chat(
            message=prompt,
            model="command-r-08-2024", # Defaulting to a universally available cohere model
            temperature=0.7,
            max_tokens=1000
        )
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# Main execution
if __name__ == "__main__":
    user_prompt = input("Enter your prompt for Cohere: ")
    print("Querying Cohere API...")
    result = query_api(user_prompt)
    print("\nResponse:")
    print(result)
