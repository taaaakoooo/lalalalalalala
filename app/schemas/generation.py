from pydantic import BaseModel
from typing import List, Optional, Union

# --- PPT Schemas ---

class SlideContent(BaseModel):
    title: str
    content: List[str]  # Bullet points or paragraphs
    notes: Optional[str] = None
    layout_index: int = 1  # 0=Title, 1=Title+Content, etc. (Standard PPT layouts)

class PPTPresentation(BaseModel):
    title: str
    subtitle: Optional[str] = None
    slides: List[SlideContent]
    theme: Optional[str] = "default" 

# --- DOCX Schemas ---

class DocxElement(BaseModel):
    type: str # "heading", "paragraph", "bullet", "numbered"
    content: str
    level: int = 1 # For headings (1-3)

class DocxDocument(BaseModel):
    title: str
    elements: List[DocxElement]
