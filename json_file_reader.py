import json

def read_json_file(filename):
    try:
        # Open and load the JSON file
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            
        print("--- Full JSON Content ---")
        # Pretty-print the entire JSON structure
        print(json.dumps(data, indent=4))
        
        print("\n--- Extracted Data ---")
        # Accessing specific keys (assuming the JSON root is a dictionary)
        if isinstance(data, dict):
            for key, value in data.items():
                print(f"{key.capitalize()}: {value}")
                
        # Accessing items if the JSON root is a list of objects
        elif isinstance(data, list):
            for index, item in enumerate(data, start=1):
                print(f"Item {index}: {item}")

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found. Please check the file path.")
    except json.JSONDecodeError as e:
        print(f"Error: Failed to decode JSON. Invalid syntax at line {e.lineno}, column {e.colno}.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Replace 'data.json' with the name of your JSON file
    file_path = "data.json"
    read_json_file(file_path)

