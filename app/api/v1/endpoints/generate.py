from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from app.schemas.generation import PPTPresentation, DocxDocument
from app.services.generator.ppt_generator import PPTGenerator
from app.services.generator.doc_generator import DocxGenerator
import os

router = APIRouter()
ppt_generator = PPTGenerator()
docx_generator = DocxGenerator()

@router.post("/ppt", response_model=dict)
async def generate_ppt(data: PPTPresentation):
    try:
        file_path = ppt_generator.generate(data)
        filename = os.path.basename(file_path)
        return {
            "status": "success",
            "filename": filename,
            "download_url": f"/api/v1/generate/download/ppt/{filename}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/docx", response_model=dict)
async def generate_docx(data: DocxDocument):
    try:
        file_path = docx_generator.generate(data)
        filename = os.path.basename(file_path)
        return {
            "status": "success",
            "filename": filename,
            "download_url": f"/api/v1/generate/download/docx/{filename}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/download/{file_type}/{filename}")
async def download_file(file_type: str, filename: str):
    if file_type not in ["ppt", "docx"]:
        raise HTTPException(status_code=400, detail="Invalid file type")
    
    if file_type == "ppt":
        directory = PPTGenerator.OUTPUT_DIR
        media_type = "application/vnd.openxmlformats-officedocument.presentationml.presentation"
    else:
        directory = DocxGenerator.OUTPUT_DIR
        media_type = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        
    file_path = os.path.join(directory, filename)
    
    # Security check: Ensure file is within the directory
    if not os.path.abspath(file_path).startswith(os.path.abspath(directory)):
         raise HTTPException(status_code=403, detail="Access denied")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
        
    return FileResponse(file_path, media_type=media_type, filename=filename)
