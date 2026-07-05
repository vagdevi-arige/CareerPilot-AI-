import os
from pypdf import PdfReader

def extract_text_from_pdf(file_path: str) -> str:
    """
    Reads a PDF file from the local file path and extracts all visible text.
    
    Args:
        file_path: The absolute or relative path to the PDF file.
        
    Returns:
        A string containing all the extracted text from the PDF.
        If an error occurs, it returns an error message.
    """
    if not os.path.exists(file_path):
        return f"Error: File not found at path {file_path}"
    
    try:
        reader = PdfReader(file_path)
        text_content = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                text_content.append(text)
        
        extracted_text = "\n".join(text_content).strip()
        if not extracted_text:
            return "Warning: The PDF seems to be empty or contains only image-based scans."
        return extracted_text
        
    except Exception as e:
        return f"Error occurred while reading the PDF: {str(e)}"
