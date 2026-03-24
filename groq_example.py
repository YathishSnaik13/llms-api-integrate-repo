# groq_example.py
import os
from groq import Groq

# Configure API
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: GROQ_API_KEY environment variable not set.")
    print("Please set it using: set GROQ_API_KEY=your_key or in powershell $env:GROQ_API_KEY=\"your_key\"")
    exit(1)

client = Groq(api_key=api_key)

def query_api(prompt):
    """Query the Groq API with a prompt"""
    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant", # Defaulting to a capable groq model
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# Main execution
if __name__ == "__main__":
    user_prompt = input("Enter your prompt for Groq: ")
    print("Querying Groq API...")
    result = query_api(user_prompt)
    print("\nResponse:")
    print(result)
