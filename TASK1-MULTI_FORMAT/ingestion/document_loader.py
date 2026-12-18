from pathlib import Path
import io

import fitz
import pytesseract
from PIL import Image
from docx import Document
from openpyxl import load_workbook


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = BASE_DIR / "input_files"


def extract_pdf(file_path):
    """Extract text from normal and scanned PDF files."""

    extracted_text = []

    pdf = fitz.open(file_path)

    for page_number, page in enumerate(pdf, start=1):

        text = page.get_text().strip()

        # OCR fallback for scanned pages
        if not text:
            pix = page.get_pixmap(dpi=200)
            image = Image.open(
                io.BytesIO(pix.tobytes("png"))
            )
            text = pytesseract.image_to_string(image)

        extracted_text.append(
            f"Page {page_number}\n{text}"
        )

    pdf.close()

    return "\n".join(extracted_text)


def extract_docx(file_path):
    """Extract text from DOCX files."""

    document = Document(file_path)

    extracted_text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_text.append(paragraph.text)

    # Extract table content
    for table in document.tables:
        for row in table.rows:
            row_text = " | ".join(
                cell.text.strip() for cell in row.cells
            )
            extracted_text.append(row_text)

    return "\n".join(extracted_text)


def extract_excel(file_path):
    """Extract data from Excel worksheets."""

    workbook = load_workbook(
        file_path,
        read_only=True,
        data_only=True
    )

    extracted_text = []

    for sheet in workbook.worksheets:

        extracted_text.append(
            f"Sheet: {sheet.title}"
        )

        for row in sheet.iter_rows(values_only=True):

            values = [
                str(value) if value is not None else ""
                for value in row
            ]

            if any(values):
                extracted_text.append(" | ".join(values))

    workbook.close()

    return "\n".join(extracted_text)


def extract_document(file_path):

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    elif extension in [".xlsx", ".xlsm"]:
        return extract_excel(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )