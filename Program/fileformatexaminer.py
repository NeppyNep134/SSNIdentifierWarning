# This file will be responsible for taking in accepted file formats and converting them into a usable format for JAM
# Accepted file formats will be .docx (Microsoft Word and Google Docs export), .pdf (various exports), and .txt (various exports)
from pathlib import Path

def check_file_type(user_file):
  with open(user_file, "rb") as f:
    header = f.read(8) # Pulls out file magic numbers
  
  if header.startswith(b"\x25\x50\x44\x46\x2d"):
    return "PDF" # Checks file magic numbers for PDF file format

  elif header.startswith((b"\x50\x4b\x03\x04", b"\x50\x4b\x05\x06", b"\x50\x4b\x07\x08")):
    return "DOCX" # Checks file magic numbers for DOCX file format

  else:
    try:
      with open(user_file, "rb") as f:
        sample = f.read(1024)
      if b"\x00" not in sample:
        sample.decode("utf-8")
        return "TXT" # Checks if file can decode easily into UTF-8, and returns TXT if true
    except UnicodeDecodeError:
      pass # If unable to decode into UTF-8, then it returns invalid file format
  return "Invalid file format" # Returns invalid file format if not UTF-8 TXT, PDF, or DOCX

def check_file_ext(user_file):
  file_ext = Path(user_file).suffix.lower() # Pulls file extension as a suffix in lowercase (for case insensitivity)
  if file_ext in {".pdf", ".docx", ".txt"}: # Uses a set of .pdf, .docx, and .txt for faster file extension reading and reduced memory overhead
    print("This is a valid file type")
    return True # If file format is correct, will return True
  else:
    print("This is an invalid file type")
    return False # If file format is incorrect, will return False
