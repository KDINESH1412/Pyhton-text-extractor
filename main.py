import pdfplumber
import os

def run_extractor():
    input_dir = "inputs"
    output_dir = "outputs"

    # Create folders if they don't exist
    for folder in [input_dir, output_dir]:
        if not os.path.exists(folder):
            os.makedirs(folder)

    # Get list of PDFs
    files = [f for f in os.listdir(input_dir) if f.endswith('.pdf')]
    
    if not files:
        print(" 'inputs' folder is empty. Drop some PDFs in there!")
        return

    print(f" Found {len(files)} files. Starting extraction...\n")

    # Standard loop without tqdm graphics
    for filename in files:
        in_path = os.path.join(input_dir, filename)
        out_path = os.path.join(output_dir, filename.replace(".pdf", ".txt"))

        # Skip logic
        if os.path.exists(out_path):
            print(f" Skipping: {filename} (Already exists)")
            continue

        # Simple text print instead of a progress bar
        print(f" Extracting: {filename}...")
        
        try:
            with pdfplumber.open(in_path) as pdf:
                text_data = [
                    f"--- Page {i+1} ---\n{p.extract_text() or '[No Text Found]'}" 
                    for i, p in enumerate(pdf.pages)
                ]
                
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write("\n\n".join(text_data))
            print(f" Success: {filename}")
        except Exception as e:
            print(f" Error processing {filename}: {e}")

    print(f"\n All tasks complete. Check the '{output_dir}' folder.")

if __name__ == "__main__":
    run_extractor()