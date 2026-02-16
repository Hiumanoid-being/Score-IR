import pdfplumber
from pathlib import Path

def extract_pdf_info(pdf_path: str) -> dict:
    """
    Extract information from a PDF file using pdfplumber.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Dictionary containing extracted text and metadata
    """
    # Normalize path separators
    pdf_path = pdf_path.replace('\\', '/')
    
    with pdfplumber.open(pdf_path) as pdf:
        results = {
            "filename": pdf_path.split('/')[-1] if '/' in pdf_path else pdf_path.split('\\')[-1],
            "num_pages": len(pdf.pages),
            "metadata": pdf.metadata,
            "pages": []
        }
        
        for i, page in enumerate(pdf.pages):
            page_data = {
                "page_number": i + 1,
                "text": page.extract_text(),
                "tables": page.extract_tables()
            }
            results["pages"].append(page_data)
    
    return results