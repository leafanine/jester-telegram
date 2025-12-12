"""
Unified AI service that works with both OpenAI and Gemini.
"""

from typing import Optional

from config import config
from src.utils import setup_logger

logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


class AIService:
    """Unified service for AI operations supporting multiple providers."""
    
    def __init__(self):
        """Initialize AI service based on selected provider."""
        self.provider = config.AI_PROVIDER
        self._service = None
        
        if self.provider == "openai":
            from src.services.openai_service import openai_service
            self._service = openai_service
            logger.info("AI Service initialized with OpenAI")
        elif self.provider == "gemini":
            from src.services.gemini_service import get_gemini_service
            self._service = get_gemini_service()
            logger.info("AI Service initialized with Gemini")
        else:
            raise ValueError(f"Invalid AI provider: {self.provider}")
    
    async def generate_image(
        self,
        prompt: str,
        image_data: Optional[bytes] = None,
        size: str = "1024x1024",
        quality: str = "standard"
    ) -> bytes:
        """
        Generate an image using the selected AI provider.
        
        Args:
            prompt: Text prompt for image generation
            image_data: Optional input image for editing/variation
            size: Image size
            quality: Image quality
        
        Returns:
            Generated image as bytes
        """
        if self.provider == "gemini":
            # Gemini doesn't support image generation directly
            raise NotImplementedError(
                "❌ Image generation is not available with Gemini.\n\n"
                "Gemini excels at image analysis but doesn't generate images.\n"
                "Please restart the bot and select OpenAI for image generation.\n\n"
                "You can still use Gemini for:\n"
                "• Image analysis (send image with 'analyze: <question>')\n"
                "• Text conversations"
            )
        
        return await self._service.generate_image(prompt, image_data, size, quality)
    
    async def analyze_image_with_vision(self, image_data: bytes, prompt: str) -> str:
        """
        Analyze an image using the selected AI provider.
        
        Args:
            image_data: Image bytes
            prompt: Question or instruction about the image
        
        Returns:
            Analysis result as text
        """
        return await self._service.analyze_image_with_vision(image_data, prompt)
    
    def get_provider_name(self) -> str:
        """Get the name of the current provider."""
        return self.provider.upper()
    
    def supports_image_generation(self) -> bool:
        """Check if current provider supports image generation."""
        return self.provider == "openai"
    
    def supports_image_analysis(self) -> bool:
        """Check if current provider supports image analysis."""
        return True  # Both providers support this


# Global instance (will be initialized in main.py)
ai_service = None


def initialize_ai_service():
    """Initialize the AI service with the selected provider."""
    global ai_service
    ai_service = AIService()
    return ai_service


def get_ai_service():
    """Get the AI service instance."""
    if ai_service is None:
        raise RuntimeError("AI service not initialized. Call initialize_ai_service() first.")
    return ai_service
