import requests
import json
import sys
import time
import os

# --- CONFIG ---
OLLAMA_GENERATE_URL = "http://127.0.0.1:11434/api/generate"
OLLAMA_TAGS_URL = "http://127.0.0.1:11434/api/tags"
LOGS_DIR = "logs"

def get_models():
    """
    Fetches the list of available models from the Ollama API.
    """
    try:
        response = requests.get(OLLAMA_TAGS_URL)
        response.raise_for_status()
        models = [model['name'] for model in response.json()['models']]
        return models
    except requests.exceptions.ConnectionError:
        print("\n--- ERROR ---")
        print("Could not connect to Ollama server.")
        print("Please make sure Ollama is running.")
        return []
    except Exception as e:
        print(f"\nAn unexpected error occurred while fetching models: {e}")
        return []

def summarize_file(filename, model_name):
    """
    Summarizes the text content of a given file and saves the summary to a log file.
    """
    try:
        with open(filename, 'r') as f:
            content = f.read()
        
        summary, stats = summarize_text(content, model_name)

        if summary:
            if not os.path.exists(LOGS_DIR):
                os.makedirs(LOGS_DIR)

            base_name = os.path.basename(filename)
            log_file_name = os.path.splitext(base_name)[0] + f"_{model_name.replace(':', '-')}_summary.txt"
            log_file_path = os.path.join(LOGS_DIR, log_file_name)

            with open(log_file_path, 'w') as log_file:
                log_file.write(summary)
            
            print(f"--- Summary saved to {log_file_path} ---")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    except Exception as e:
        print(f"Error reading or writing file: {e}")

def summarize_text(text_content, model_name):
    """
    Sends text to the local Ollama server for summarization and returns the summary and stats.
    """
    prompt = f"Summarize the following text into one or two concise sentences:\n\n{text_content}"
    payload = {
        "model": model_name,
        "prompt": prompt,
        "stream": False
    }

    print(f"--- Sending text to '{model_name}'. This will take a moment... ---")
    
    start_time = time.time()

    try:
        response = requests.post(OLLAMA_GENERATE_URL, data=json.dumps(payload))
        response.raise_for_status()
        
        end_time = time.time()
        
        response_data = response.json()
        summary = response_data['response'].strip()
        
        original_word_count = len(text_content.split())
        summary_word_count = len(summary.split())
        time_taken = end_time - start_time
        
        stats = {
            "original_word_count": original_word_count,
            "summary_word_count": summary_word_count,
            "time_taken": f"{time_taken:.2f} seconds"
        }

        print("\n--- SUMMARY ---")
        print(summary)
        print("\n--- STATISTICS ---")
        print(f"Original word count: {stats['original_word_count']}")
        print(f"Summary word count: {stats['summary_word_count']}")
        print(f"Time taken: {stats['time_taken']}")
        
        return summary, stats

    except requests.exceptions.ConnectionError:
        print("\n--- ERROR ---")
        print("Could not connect to Ollama server.")
        return None, None

    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        return None, None

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python summarize.py <filename>")
        sys.exit(1)

    filename = sys.argv[1]
    models = get_models()

    if not models:
        sys.exit(1)

    print("Available models:")
    for i, model in enumerate(models):
        print(f"  {i + 1}: {model}")

    try:
        choice = int(input("Enter the number of the model you want to use: ")) - 1
        if 0 <= choice < len(models):
            selected_model = models[choice]
            summarize_file(filename, selected_model)
        else:
            print("Invalid choice.")
    except ValueError:
        print("Invalid input. Please enter a number.")

