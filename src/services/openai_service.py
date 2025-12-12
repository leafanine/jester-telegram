"""
OpenAI service for image generation.
"""

import io
import base64
from typing import Optional
from openai import OpenAI
from PIL import Image

from config import config
from src.utils import setup_logger

logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


class OpenAIService:
    """Service for interacting with OpenAI API for image generation."""
    
    def __init__(self):
        """Initialize OpenAI client."""
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.OPENAI_MODEL
        logger.info(f"OpenAI service initialized with model: {self.model}")
    
    async def generate_image(
        self,
        prompt: str,
        image_data: Optional[bytes] = None,
        size: str = "1024x1024",
        quality: str = "standard"
    ) -> bytes:
        """
        Generate an image using OpenAI's DALL-E API.
        
        Args:
            prompt: Text prompt for image generation
            image_data: Optional input image for editing/variation
            size: Image size (1024x1024, 1792x1024, or 1024x1792)
            quality: Image quality (standard or hd)
        
        Returns:
            Generated image as bytes
        """
        try:
            logger.info(f"Generating image with prompt: {prompt[:100]}...")
            
            if image_data:
                # If image is provided, use it for editing or variation
                response = await self._generate_with_image(prompt, image_data, size, quality)
            else:
                # Generate image from text prompt only
                response = self.client.images.generate(
                    model="dall-e-3",
                    prompt=prompt,
                    size=size,
                    quality=quality,
                    n=1,
                )
            
            # Get the image URL from response
            image_url = response.data[0].url
            
            # Download the image
            import requests
            image_response = requests.get(image_url)
            image_response.raise_for_status()
            
            logger.info("Image generated successfully")
            return image_response.content
            
        except Exception as e:
            logger.error(f"Error generating image: {str(e)}")
            raise
    
    async def _generate_with_image(
        self,
        prompt: str,
        image_data: bytes,
        size: str,
        quality: str
    ) -> any:
        """
        Generate image variation or edit based on input image.
        
        Args:
            prompt: Text prompt
            image_data: Input image bytes
            size: Image size
            quality: Image quality
        
        Returns:
            OpenAI API response
        """
        # Convert image to PNG format if needed
        image = Image.open(io.BytesIO(image_data))
        
        # Ensure image is in RGBA mode for transparency
        if image.mode != 'RGBA':
            image = image.convert('RGBA')
        
        # Save to bytes
        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='PNG')
        img_byte_arr.seek(0)
        
        # Use image edit endpoint
        response = self.client.images.edit(
            model="dall-e-2",  # Only DALL-E 2 supports image editing
            image=img_byte_arr,
            prompt=prompt,
            n=1,
            size=size
        )
        
        return response
    
    async def analyze_image_with_vision(self, image_data: bytes, prompt: str) -> str:
        """
        Analyze an image using GPT-4 Vision.
        
        Args:
            image_data: Image bytes
            prompt: Question or instruction about the image
        
        Returns:
            Analysis result as text
        """
        try:
            logger.info("Analyzing image with GPT-4 Vision")
            
            # Encode image to base64
            base64_image = base64.b64encode(image_data).decode('utf-8')
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": prompt},
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500
            )
            
            result = response.choices[0].message.content
            logger.info("Image analysis completed")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing image: {str(e)}")
            raise


# Create singleton instance
openai_service = OpenAIService()
