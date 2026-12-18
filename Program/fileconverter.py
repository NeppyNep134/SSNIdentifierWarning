# This file will be responsible for taking PDF files and DOCX files to be converted to TXT files.
import pypdf
import docx2txt
from pypdf import PdfReader

def docx_convert(user_file):
  text = docx2txt.process(user_file) # Converts from DOCX to TXT
  return text # Returns text as TXT

def pdf_convert(user_file):
  reader = PdfReader(user_file) # Reads the PDF
  text = ""
  for page in reader.pages:
    text += page.extract_text() + "\n" # Writes to text the text from PDF
  return text # Returns text as TXT
