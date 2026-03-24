# AI API Integration

This project demonstrates how to integrate and work with multiple Generative AI APIs using Python.

## Task
The user specifically requested implementations for:
1. **Groq**
2. **Ollama**
3. **Cohere**

## Setup Instructions

1. Ensure you have Python 3.8+ installed.
2. Clone this repository or download the files.
3. Open a terminal in the `ai-api-integration` directory.
4. Install the required Python libraries:
   ```bash
   pip install -r requirements.txt
   ```

## Obtaining API Keys & Running Programs

### 1. Groq
- **API Key**: Sign up at [Groq Console](https://console.groq.com/). Navigate to "API Keys" and create a new key.
- **Environment Variable**:
  - Windows PowerShell: `$env:GROQ_API_KEY="your-key"`
  - Linux/Mac: `export GROQ_API_KEY="your-key"`
- **Run**:
  ```bash
  python groq_example.py
  ```

### 2. Ollama (No API Key Required)
- **Setup**: Download and install Ollama from [ollama.ai](https://ollama.ai/).
- **Model**: Open your terminal and pull a model, for example `llama2`:
  ```bash
  ollama pull llama2
  ```
- **Run**:
  Ensure the Ollama service is running in the background. Note: this script defaults to `llama2`.
  ```bash
  python ollama_example.py
  ```

### 3. Cohere
- **API Key**: Sign up at [Cohere Dashboard](https://dashboard.cohere.com/). Create an API Key in your dashboard.
- **Environment Variable**:
  - Windows PowerShell: `$env:COHERE_API_KEY="your-token"`
  - Linux/Mac: `export COHERE_API_KEY="your-token"`
- **Run**:
  ```bash
  python cohere_example.py
  ```

### 4. Multi-API Query (Bonus)
This script combines all models into a single interactive program.
- **Run**:
  ```bash
  python multi_api_query.py
  ```

## Screenshots
Run each script, test them with a basic prompt, and take screenshots of the output. Save the screenshots into the `screenshots/` directory. Example names:
- `screenshots/groq_output.png`
- `screenshots/ollama_output.png`
- `screenshots/cohere_output.png`
