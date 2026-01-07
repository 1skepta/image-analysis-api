from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import logging

from app.services.analysis_service import AnalysisService

logger = logging.getLogger(__name__)

router = APIRouter()
analysis_service = AnalysisService()


class AnalyzeRequest(BaseModel):
    image_id: str


@router.post("/analyze")
async def analyze_image(request: AnalyzeRequest):
    try:
        image_id = request.image_id
        
        if not analysis_service.image_exists(image_id):
            raise HTTPException(
                status_code=404,
                detail=f"Image with id '{image_id}' not found. Please upload the image first."
            )
        
        result = analysis_service.analyze_image(image_id)
        logger.info(f"Analysis completed for image_id={image_id}")
        
        return result
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error analyzing image: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Internal server error: {str(e)}"
        )

