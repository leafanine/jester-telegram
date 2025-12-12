"""
Unit tests for OpenAI service.
"""

import pytest
from unittest.mock import Mock, patch, AsyncMock
from src.services.openai_service import OpenAIService


@pytest.fixture
def openai_service():
    """Create OpenAI service instance for testing."""
    with patch('src.services.openai_service.OpenAI'):
        service = OpenAIService()
        return service


@pytest.mark.asyncio
async def test_generate_image_text_only(openai_service):
    """Test image generation from text prompt only."""
    # Mock the OpenAI response
    mock_response = Mock()
    mock_response.data = [Mock(url="https://example.com/image.png")]
    
    with patch.object(openai_service.client.images, 'generate', return_value=mock_response):
        with patch('requests.get') as mock_get:
            mock_get.return_value.content = b'fake_image_data'
            mock_get.return_value.raise_for_status = Mock()
            
            result = await openai_service.generate_image("A beautiful sunset")
            
            assert result == b'fake_image_data'
            openai_service.client.images.generate.assert_called_once()


@pytest.mark.asyncio
async def test_analyze_image_with_vision(openai_service):
    """Test image analysis with GPT-4 Vision."""
    # Mock the OpenAI response
    mock_response = Mock()
    mock_response.choices = [Mock(message=Mock(content="This is a test image"))]
    
    with patch.object(openai_service.client.chat.completions, 'create', return_value=mock_response):
        result = await openai_service.analyze_image_with_vision(
            b'fake_image_data',
            "What's in this image?"
        )
        
        assert result == "This is a test image"
        openai_service.client.chat.completions.create.assert_called_once()


@pytest.mark.asyncio
async def test_generate_image_error_handling(openai_service):
    """Test error handling in image generation."""
    with patch.object(openai_service.client.images, 'generate', side_effect=Exception("API Error")):
        with pytest.raises(Exception) as exc_info:
            await openai_service.generate_image("Test prompt")
        
        assert "API Error" in str(exc_info.value)
