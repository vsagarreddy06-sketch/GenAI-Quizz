
import fitz
from docx import Document
from pptx import Presentation
from io import BytesIO


def extract_text(uploaded_file):

    filename = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    text = ""

    # Read PDF
    if filename.endswith(".pdf"):
        pdf = fitz.open(stream=file_bytes, filetype="pdf")

        for page in pdf:
            text += page.get_text() + "\n"

        pdf.close()

    # Read DOCX
    elif filename.endswith(".docx"):
        doc = Document(BytesIO(file_bytes))

        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"

    # Read TXT
    elif filename.endswith(".txt"):
        text = file_bytes.decode("utf-8", errors="ignore")

    # Read PPTX
    elif filename.endswith(".pptx"):
        presentation = Presentation(BytesIO(file_bytes))

        for slide in presentation.slides:
            for shape in slide.shapes:
                if shape.has_text_frame:
                    text += shape.text + "\n"

    else:
        raise ValueError("Unsupported file format.")

    text = text.strip()

    if not text:
        raise ValueError(
            "No readable text found in this document."
        )

    return text
