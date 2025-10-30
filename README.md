# Text Summarizer with Ollama

This project provides a Python script that summarizes text files using a locally running Ollama instance. It allows users to select from available Ollama models, generates a summary, and saves it to a log file while displaying performance statistics.

## Features

- **Dynamic Model Selection**: Automatically detects and lists available Ollama models for the user to choose from.
- **Text Summarization**: Summarizes the content of any given text file.
- **Performance Statistics**: Displays useful statistics, including the original and summary word counts, and the time taken for summarization.
- **Logging**: Saves each generated summary to a `.txt` file in the `logs` directory for future reference.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3**: The script is written in Python 3.
- **Ollama**: A running local instance of Ollama. You can download it from [ollama.ai](https://ollama.ai/).
- **Ollama Models**: At least one model pulled in Ollama (e.g., `tinyllama`). You can pull a model using the command: `ollama pull tinyllama`.
- **Python Dependencies**: The script requires the `requests` library. You can install it via pip:
  ```bash
  pip install requests
  ```

## Installation

1. **Clone the repository** or download the script to your local machine.
2. **Install dependencies**:
   ```bash
   pip install -e .
   ```

## How to Run

1. **Open your terminal** and navigate to the project directory.
2. **Run the script** with the path to the text file you want to summarize as a command-line argument:
   ```bash
   python src/smol_llm_app/summarize.py data/article.txt
   ```
3. **Select a model**: The script will list all the Ollama models available on your system. Enter the number corresponding to the model you wish to use.

   Example prompt:
   ```
   Available models:
     1: tinyllama:latest
     2: qwen2:0.5b
   Enter the number of the model you want to use: 1
   ```

4. **View the output**: The script will then display the summary and performance statistics on the console and save the summary to a file.

## Script Output

After running the script, you will see the following in your terminal:

- **Summary**: The generated summary of the text file.
- **Statistics**: 
  - **Original word count**: The total number of words in the source file.
  - **Summary word count**: The total number of words in the generated summary.
  - **Time taken**: The duration of the summarization process.
- **Log File**: A confirmation message indicating that the summary has been saved to the `logs` directory.

Example output:
```
--- SUMMARY ---
The summary of the article will be printed here.

--- STATISTICS ---
Original word count: 500
Summary word count: 50
Time taken: 5.21 seconds
--- Summary saved to logs/article_tinyllama-latest_summary.txt ---
```

## Development Conventions

- **Modular Design**: The script is organized into functions with clear responsibilities (e.g., fetching models, summarizing text, handling files).
- **Error Handling**: Includes `try-except` blocks to manage potential issues like file-not-found errors or connection problems with the Ollama server.
- **User Interaction**: Provides clear prompts and feedback to the user.
- **Configuration**: Key settings like API URLs are stored in constants for easy modification.
