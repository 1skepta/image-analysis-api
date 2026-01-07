from fastapi import APIRouter, UploadFile, File, HTTPException
import logging
import uuid

from app.services.image_service import ImageService
from app.utils.validators import validate_image

logger = logging.getLogger(__name__)

router = APIRouter()
image_service = ImageService()


@router.post("/upload", response_model=dict)
async def upload_image(file: UploadFile = File(...)):
    try:
        if not validate_image(file):
            raise HTTPException(
                status_code=400,
                detail="Invalid file type. Only JPEG and PNG images are allowed."
            )
        
        contents = await file.read()
        file_size = len(contents)
        
        max_size = 5 * 1024 * 1024
        if file_size > max_size:
            raise HTTPException(
                status_code=400,
                detail=f"File size exceeds 5MB limit. Current size: {file_size / (1024 * 1024):.2f}MB"
            )
        
        image_id = str(uuid.uuid4())
        await image_service.save_image(image_id, contents, file.filename)
        
        logger.info(f"Image uploaded successfully: image_id={image_id}, size={file_size} bytes")
        
        return {
            "image_id": image_id,
            "filename": file.filename,
            "size": file_size
        }
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error uploading image: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

