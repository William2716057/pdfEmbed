# PDF JavaScript Embedder

A Python script allows you to embed custom JavaScript code inside a PDF file using the pikepdf
library. The embedded JavaScript runs automatically when the PDF is opened in a compatible PDF viewer (e.g., Adobe Acrobat).

## Features

- Embed any JavaScript code directly into a new PDF.
- Automatically sets the script to execute when the PDF opens.
- Simple input-based interface — no extra configuration needed.

## Requirements

Make sure you have Python 3 installed, then install pikepdf:
```
pip install pikepdf
```

## Usage

1. Save the script as embed_js_pdf.py.

Run the script:
```
python3 embeddedPDF.py

```
2. Enter your JavaScript code when prompted.
3. Enter the desired output filename (without .pdf).
4. The script will generate a new PDF file with your embedded JavaScript.

## Example
```
Enter JavaScript code: app.alert("Hello from PDF JavaScript!");
Enter filename: hello_pdf
```

## Notes
- Not all PDF readers execute JavaScript for security reasons.
- Always verify that your embedded scripts are safe and do not perform malicious actions.
- For security and ethical use, this tool is meant for educational and research purposes only.
