import os
from urllib import response
from LLMcalls import chat_ollama, add_to_csv

def classify_reports():
    """
    Reads all .txt files in the Reports folder, classifies them,
    and saves the results to a CSV file, printing the results to the terminal.
    """
    reports_folder = "Reports"
    results_file = os.path.join(reports_folder, "classification_results.csv")
    classification_labels = ["Bug", "Question", "Feature Request"]

    # Ensure the Reports directory exists
    if not os.path.exists(reports_folder):
        os.makedirs(reports_folder)
        print(f"Created directory: {reports_folder}")

    # Find all .txt files in the Reports folder
    txt_files = [f for f in os.listdir(reports_folder) if f.endswith('.txt')]

    if not txt_files:
        print(f"No .txt files found in the {reports_folder} folder. Exiting.")
        return

    print(f"Found {len(txt_files)} report(s) to classify.")

    results = []

    for filename in txt_files:
        file_path = os.path.join(reports_folder, filename)
        print(f"--- Processing {filename} ---")
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Define the classification prompt
            prompt = f"""
            Classify the following report content into one of these categories: Bug, Question, or Feature Request.
            Report Content:
            ---
            {content}
            ---
            Reply with only one category: Bug, Question, or Feature Request.
            Do not include explanations or formatting.
            """
            
            # Call the LLM function
            response = chat_ollama(model="gemma4:e2b", prompt=prompt)

            # Extract the text from the response
            classification = response['message']['content']

            # Display the original AI response
            print("Raw AI response:", classification)

            # Match the response against the allowed categories
            classified_type = "Unknown"
            for label in classification_labels:
                if classification.strip().lower() == label.lower():
                    classified_type = label
                    break
            
            print(f"Classification for {filename}: {classified_type}")
            
            results.append({
                "Filename": filename,
                "Classification": classified_type
            })

        except Exception as e:
            print(f"Error processing file {filename}: {e}")
            results.append({
                "Filename": filename,
                "Classification": f"Error: {type(e).__name__}"
            })

    # Save results to CSV
    if results:
        try:
            # Create the CSV file with column headers
            add_to_csv(results_file, ["Filename", "Classification"], new=True)

            # Save each result as an individual row
            for result in results:
                add_to_csv(results_file, [result["Filename"], result["Classification"]])
            print(f"\nSuccessfully saved classification results to {results_file}")
        except Exception as e:
            print(f"\nError saving CSV file: {e}")
    else:
        print("\nNo results were generated to save.")

if __name__ == "__main__":
    classify_reports()