from pptx import Presentation
from app.schemas.generation import PPTPresentation
import os
import uuid

class PPTGenerator:
    OUTPUT_DIR = "data/generated/ppt"

    def __init__(self):
        os.makedirs(self.OUTPUT_DIR, exist_ok=True)

    def generate(self, data: PPTPresentation) -> str:
        """
        Generates a PPTX file from the provided data.
        Returns the path to the generated file.
        """
        prs = Presentation()

        # 1. Create Title Slide
        title_slide_layout = prs.slide_layouts[0]
        slide = prs.slides.add_slide(title_slide_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]

        title.text = data.title
        if data.subtitle:
            subtitle.text = data.subtitle

        # 2. Create Content Slides
        for slide_data in data.slides:
            # Use layout_index (default to 1 for Title + Content)
            # 0: Title, 1: Title+Content, 2: Section Header, etc.
            layout_index = slide_data.layout_index if 0 <= slide_data.layout_index < len(prs.slide_layouts) else 1
            slide_layout = prs.slide_layouts[layout_index]
            slide = prs.slides.add_slide(slide_layout)

            # Set Title
            if slide.shapes.title:
                slide.shapes.title.text = slide_data.title

            # Set Content (Bullet points)
            # Find the body placeholder (usually index 1 in standard layouts)
            if len(slide.placeholders) > 1:
                body_shape = slide.placeholders[1]
                if hasattr(body_shape, "text_frame"):
                    tf = body_shape.text_frame
                    tf.clear()  # clear default text
                    
                    for point in slide_data.content:
                        p = tf.add_paragraph()
                        p.text = point
                        p.level = 0 # Top level bullet

            # Add Notes
            if slide_data.notes:
                notes_slide = slide.notes_slide
                text_frame = notes_slide.notes_text_frame
                text_frame.text = slide_data.notes

        # 3. Save File
        filename = f"{uuid.uuid4()}.pptx"
        file_path = os.path.join(self.OUTPUT_DIR, filename)
        prs.save(file_path)

        return file_path
