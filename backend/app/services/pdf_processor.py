import re
from fastapi import UploadFile
import pypdf
import io
from typing import List

class PDFProcessor:
    def __init__(self):
        pass

    def _clean_text(self, text: str) -> str:
        # 1. Normalize whitespace (tabs, non-breaking spaces to single space)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # 2. Fix "s p a c e d   o u t" text common in some PDF encodings
        # Look for patterns where single chars are separated by spaces
        # This regex matches (char space)+ char, e.g. "T h i s"
        # We limit it to words of length 3+ to avoid merging "a I" types of things incorrectly
        def repl(match):
            return match.group(0).replace(" ", "")
            
        # Regex explanation:
        # \b: word boundary
        # [A-Za-z]: a letter
        # (?: [A-Za-z])+: followed by space and letter, repeated
        # \b: end word boundary
        # We only target sequences that look like words
        text = re.sub(r'\b(?:[A-Za-z] ){2,}[A-Za-z]\b', repl, text)
        
        return text

    async def extract_text(self, file: UploadFile) -> str:
        content = await file.read()
        pdf_reader = pypdf.PdfReader(io.BytesIO(content))
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return self._clean_text(text)

    def chunk_text(self, text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
        # Simple chunking for now
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks
