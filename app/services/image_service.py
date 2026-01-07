from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class ImageService:
    def __init__(self, upload_dir: str = "uploads"):
        self.upload_dir = Path(upload_dir)
        self.upload_dir.mkdir(exist_ok=True)
    
    async def save_image(self, image_id: str, file_content: bytes, original_filename: str) -> str:
        file_ext = Path(original_filename).suffix.lower()
        if not file_ext:
            file_ext = ".jpg"
        
        filename = f"{image_id}{file_ext}"
        file_path = self.upload_dir / filename
        
        with open(file_path, "wb") as f:
            f.write(file_content)
        
        logger.info(f"Image saved to {file_path}")
        return str(file_path)
    
    def get_image_path(self, image_id: str) -> Path:
        for ext in [".jpg", ".jpeg", ".png"]:
            file_path = self.upload_dir / f"{image_id}{ext}"
            if file_path.exists():
                return file_path
        return None
    
    def image_exists(self, image_id: str) -> bool:
        return self.get_image_path(image_id) is not None

