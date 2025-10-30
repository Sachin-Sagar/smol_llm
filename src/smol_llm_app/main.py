import sys
from smol_llm_app.summarize import summarize_file, get_models

def main():
    # 1. Check if the user provided a filename
    if len(sys.argv) < 2:
        print("Error: You must provide a filename to summarize.")
        print("Usage: smol-llm-app <filename>")
        sys.exit(1) # Exit the script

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
            # 2. Summarize the file
            summarize_file(filename, selected_model)
        else:
            print("Invalid choice.")
            sys.exit(1)
    except ValueError:
        print("Invalid input. Please enter a number.")
        sys.exit(1)


if __name__ == "__main__":
    main()
