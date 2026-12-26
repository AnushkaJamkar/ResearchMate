
from pypdf import PdfReader
from pypdf.errors import LimitReachedError, PdfReadError
from pathlib import Path
from text_cleaner import clean_text


# Validate PDF file
def validate_pdf(file_path):
    path = Path(file_path)

    if not path.is_file():
        return False

    if path.suffix.lower() != ".pdf":
        return False

    return True


# Extract and clean PDF text
def extract_pdf_text(file_path):

    # Document-level error handling
    try:
        reader = PdfReader(file_path)

        if reader.is_encrypted:
            print("Password-protected PDF is not supported.")
            return []

        pdf_pages = reader.pages
        total_pages = len(pdf_pages)

    except PdfReadError:
        print("Invalid or corrupted PDF.")
        return []

    except OSError:
        print("Unable to access the PDF file.")
        return []

    pages = []

    # Page-wise text extraction
    for page_number in range(1, total_pages + 1):
        try:
            page = pdf_pages[page_number - 1]

            text = page.extract_text() or ""
            text = clean_text(text)

            if not text.strip():
                status = "empty"
            else:
                status = "success"

            pages.append({
                "page_number": page_number,
                "text": text,
                "status": status
            })

        except (LimitReachedError, PdfReadError):
            print(f"Warning: Could not process page {page_number}")

            pages.append({
                "page_number": page_number,
                "text": "",
                "status": "failed"
            })

    return pages


# Main program
if __name__ == "__main__":

    file_path = input("Enter PDF file name: ").strip()

    if not validate_pdf(file_path):
        print("Invalid PDF file.")

    else:
        pages = extract_pdf_text(file_path)

        if not pages:
            print("No pages available for processing.")
            raise SystemExit

        successful = sum(
            1 for page in pages
            if page["status"] == "success"
        )

        empty = sum(
            1 for page in pages
            if page["status"] == "empty"
        )

        failed = sum(
            1 for page in pages
            if page["status"] == "failed"
        )

        # Display processing statistics
        print("Total pages:", len(pages))
        print("Processed pages:", successful)
        print("Empty pages:", empty)
        print("Failed pages:", failed)

        # Display first successful page preview
        for page in pages:
            if page["status"] == "success":
                print("\nCleaned text preview:")
                print(page["text"][:500])
                break
