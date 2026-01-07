import random
import logging
from pathlib import Path

from app.services.image_service import ImageService

logger = logging.getLogger(__name__)


class AnalysisService:
    def __init__(self, upload_dir: str = "uploads"):
        self.image_service = ImageService(upload_dir)
        self.skin_types = ["Oily", "Dry", "Combination", "Normal", "Sensitive"]
        self.issues = [
            "Hyperpigmentation",
            "Acne",
            "Fine Lines",
            "Dark Spots",
            "Uneven Texture",
            "Redness",
            "Dry Patches",
            "Pores"
        ]
    
    def image_exists(self, image_id: str) -> bool:
        return self.image_service.image_exists(image_id)
    
    def analyze_image(self, image_id: str) -> dict:
        image_path = self.image_service.get_image_path(image_id)
        if not image_path:
            raise ValueError(f"Image with id '{image_id}' not found")
        
        random.seed(hash(image_id) % (2**32))
        
        skin_type = random.choice(self.skin_types)
        num_issues = random.randint(1, 3)
        detected_issues = random.sample(self.issues, num_issues)
        confidence = round(random.uniform(0.70, 0.95), 2)
        
        random.seed()
        
        result = {
            "image_id": image_id,
            "skin_type": skin_type,
            "issues": detected_issues,
            "confidence": confidence
        }
        
        logger.info(f"Analysis completed for {image_id}: {skin_type}, {len(detected_issues)} issues")
        
        return result

