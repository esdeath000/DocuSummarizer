import io
from PIL import Image
import fitz  # PyMuPDF
import numpy as np
import easyocr

# Initialize EasyOCR reader once (supports multiple languages, default English)
# You can add more langs e.g. ["en", "hi"] if you want Hindi + English
reader = easyocr.Reader(["en"], gpu=False)


def extract_text_from_pdf(file_bytes: bytes, lang: str = "en") -> str:
    """
    Extract text from a PDF using OCR (EasyOCR).
    Each page is rasterized to an image and passed to EasyOCR.
    """
    text_parts = []
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        for page in doc:
            # Convert PDF page to image
            matrix = fitz.Matrix(2.0, 2.0)  # higher resolution for better OCR
            pix = page.get_pixmap(matrix=matrix, alpha=False)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")

            # OCR with EasyOCR
            result = reader.readtext(np.array(img), detail=0)
            text_parts.append(" ".join(result))

    return "\n".join(text_parts).strip()


def extract_text_from_image(file_bytes: bytes, lang: str = "en") -> str:
    """
    Extract text from an image using OCR (EasyOCR).
    """
    image = Image.open(io.BytesIO(file_bytes)).convert("RGB")
    result = reader.readtext(np.array(image), detail=0)
    return " ".join(result)



# import io
# from PIL import Image
# import pytesseract
# import fitz


# def extract_text_from_pdf(file_bytes: bytes, lang: str = "eng") -> str:
#     """
#     Extract text from a PDF using OCR only.
#     Every page is rasterized and sent through Tesseract.
#     """
#     text_parts = []
#     with fitz.open(stream=file_bytes, filetype="pdf") as doc:
#         for page in doc:
#             matrix = fitz.Matrix(2.0, 2.0)
#             pix = page.get_pixmap(matrix=matrix, alpha=False)
#             img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
#             text = pytesseract.image_to_string(img, lang=lang)
#             text_parts.append(text)

#     return "\n".join(text_parts).strip()


# def extract_text_from_image(file_bytes: bytes, lang: str = "eng") -> str:
#     """
#     Extract text from an image using OCR.
#     """
#     image = Image.open(io.BytesIO(file_bytes)).convert("RGB")
#     return pytesseract.image_to_string(image, lang=lang)



