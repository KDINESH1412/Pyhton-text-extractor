# PDF Batch Text Extractor 📄➡️📑

A high-performance Python utility designed to automate the extraction of text from multiple PDF documents simultaneously. 

## 🚀 Key Features
- **Batch Processing:** Automatically scans the `inputs/` folder and processes all PDFs.
- **Progress Tracking:** Integrated `tqdm` progress bar for real-time status updates during large batches.
- **Smart Skip Logic:** Prevents redundant processing by skipping files that have already been converted.
- **Encoding Optimized:** Uses UTF-8 encoding to ensure special characters and symbols are preserved.

## 🧠 Why 'pdfplumber'?
I chose `pdfplumber` over standard libraries like `PyPDF2` because of its superior precision. While basic libraries often struggle with complex layouts, `pdfplumber` allows for granular control over character extraction, making it much more reliable for structured documents and tables.

## 🛠️ Installation
1. Clone: `git clone https://github.com/KDINESH1412/pdf-text-extractor.git`
2. Install: `pip install -r requirements.txt`
3. Usage: Place PDFs in `/inputs` and run `python main.py`