import os
import sys
import glob

# Try importing libraries, if fail gracefully print error.
try:
    from pptx import Presentation
except ImportError:
    Presentation = None

try:
    from docx import Document
except ImportError:
    Document = None

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

def extract_pptx(filepath):
    if not Presentation: return "ERROR: python-pptx not installed"
    text = []
    try:
        prs = Presentation(filepath)
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text.append(shape.text)
    except Exception as e:
        return f"Error extracting PPTX: {str(e)}"
    return "\n".join(text)

def extract_docx(filepath):
    if not Document: return "ERROR: python-docx not installed"
    text = []
    try:
        doc = Document(filepath)
        for para in doc.paragraphs:
            text.append(para.text)
    except Exception as e:
        return f"Error extracting DOCX: {str(e)}"
    return "\n".join(text)

def extract_pdf(filepath):
    if not fitz: return "ERROR: PyMuPDF not installed"
    text = []
    try:
        doc = fitz.open(filepath)
        for page in doc:
            text.append(page.get_text())
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"
    return "\n".join(text)

def process_directory(directory):
    files = glob.glob(os.path.join(directory, "**/*"), recursive=True)
    count = 0
    for file in files:
        if os.path.isfile(file):
            ext = os.path.splitext(file)[1].lower()
            text_content = ""
            target_txt_path = file + "_extracted.txt" 
            
            # Skip if already extracted
            if os.path.exists(target_txt_path):
                continue

            if ext == '.pptx':
                print(f"Extracting PPTX: {file}")
                text_content = extract_pptx(file)
            elif ext == '.docx':
                print(f"Extracting DOCX: {file}")
                text_content = extract_docx(file)
            elif ext == '.pdf':
                print(f"Extracting PDF: {file}")
                text_content = extract_pdf(file)
            else:
                continue

            with open(target_txt_path, "w", encoding="utf-8") as f:
                f.write(f"--- Origin: {os.path.basename(file)} ---\n")
                f.write(text_content)
            count += 1
    print(f"Processed {count} binary files.")

if __name__ == "__main__":
    raw_dir = os.path.normpath(r"c:\01_An je Hyun\02_잡다한 거\Antigravity_WorkFile\위키에이전트\00_Raw")
    process_directory(raw_dir)
