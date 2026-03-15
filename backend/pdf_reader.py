import fitz
from docx import Document

# function to read PDF files
def read_pdf(file_path):

    text = ""
    doc = fitz.open(file_path)

    for page in doc:
        text += page.get_text()

    return text


# function to read Word documents
def read_docx(file_path):

    doc = Document(file_path)

    text = ""

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text


# function to read text files
def read_txt(file_path):

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


# detect file type automatically
def extract_text(file_path):

    if file_path.endswith(".pdf"):
        return read_pdf(file_path)

    elif file_path.endswith(".docx"):
        return read_docx(file_path)

    elif file_path.endswith(".txt"):
        return read_txt(file_path)

    else:
        return "Unsupported file format"