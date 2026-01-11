from PyPDF2 import PdfReader


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Converts a text-based PDF into plain text.

    Args:
        pdf_path (str): Path of uploaded PDF file

    Returns:
        str: Extracted plain text from PDF
    """

    extracted_text = ""

    try:
        # Open PDF document
        reader = PdfReader(pdf_path)

        # Loop through each page
        for page_number, page in enumerate(reader.pages):
            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

    except Exception as e:
        # Safe fallback: do not crash the system
        print(f"[PDF_READER_ERROR] Failed to read PDF: {e}")

    # Final clean text
    return extracted_text.strip()
