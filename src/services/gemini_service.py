"""
Google Gemini service for image generation and analysis.
"""

import io
from typing import Optional
import google.generativeai as genai
from PIL import Image

from config import config
from src.utils import setup_logger

logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


class GeminiService:
    """Service for interacting with Google Gemini API for image generation and analysis."""
    
    def __init__(self):
        """Initialize Gemini client."""
        genai.configure(api_key=config.GEMINI_API_KEY)
        self.model_name = config.GEMINI_MODEL
        self.vision_model = genai.GenerativeModel(self.model_name)
        logger.info(f"Gemini service initialized with model: {self.model_name}")
    
    async def generate_image(
        self,
        prompt: str,
        image_data: Optional[bytes] = None,
        size: str = "1024x1024",
        quality: str = "standard"
    ) -> bytes:
        """
        Generate an image using Gemini's Imagen API.
        
        Note: As of now, Gemini primarily focuses on image understanding.
        For image generation, we'll use the text-to-image capabilities when available.
        
        Args:
            prompt: Text prompt for image generation
            image_data: Optional input image for editing/variation
            size: Image size (not used in Gemini currently)
            quality: Image quality (not used in Gemini currently)
        
        Returns:
            Generated image as bytes
        """
        try:
            logger.info(f"Generating image with Gemini, prompt: {prompt[:100]}...")
            
            # Note: Gemini's image generation is through Imagen
            # This is a placeholder - you'll need to use the actual Imagen API
            # For now, we'll return an error message
            raise NotImplementedError(
                "Gemini image generation requires Imagen API. "
                "Please use OpenAI for image generation, or implement Imagen integration."
            )
            
        except Exception as e:
            logger.error(f"Error generating image with Gemini: {str(e)}")
            raise
    
    async def analyze_image_with_vision(self, image_data: bytes, prompt: str) -> str:
        """
        Analyze an image using Gemini Vision.
        
        Args:
            image_data: Image bytes
            prompt: Question or instruction about the image
        
        Returns:
            Analysis result as text
        """
        try:
            logger.info("Analyzing image with Gemini Vision")
            
            # Convert bytes to PIL Image
            image = Image.open(io.BytesIO(image_data))
            
            # Create the prompt with image
            response = self.vision_model.generate_content([prompt, image])
            
            # Wait for response
            response.resolve()
            
            result = response.text
            logger.info("Image analysis completed with Gemini")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing image with Gemini: {str(e)}")
            raise
    
    async def generate_text_response(self, prompt: str) -> str:
        """
        Generate a text response using Gemini.
        
        Args:
            prompt: Text prompt
        
        Returns:
            Generated text response
        """
        try:
            logger.info(f"Generating text response with Gemini: {prompt[:100]}...")
            
            response = self.vision_model.generate_content(prompt)
            response.resolve()
            
            result = response.text
            logger.info("Text generation completed with Gemini")
            return result
            
        except Exception as e:
            logger.error(f"Error generating text with Gemini: {str(e)}")
            raise


# Create singleton instance (will be initialized only if Gemini is selected)
gemini_service = None


def get_gemini_service():
    """Get or create Gemini service instance."""
    global gemini_service
    if gemini_service is None:
        gemini_service = GeminiService()
    return gemini_service
