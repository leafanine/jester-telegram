"""
Message handler for processing user messages and images.
"""

import io
from telegram import Update
from telegram.ext import ContextTypes

from config import config
from src.services import get_ai_service
from src.utils import setup_logger

logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE, prompt: str = None):
    """
    Handle text messages for image generation.
    
    Args:
        update: Telegram update object
        context: Telegram context object
        prompt: Optional prompt (if called from command)
    """
    user = update.effective_user
    message_text = prompt or update.message.text
    
    logger.info(f"User {user.id} requested image generation with prompt: {message_text[:100]}")
    
    # Send "generating" message
    status_message = await update.message.reply_text(
        "🎨 Generating your image... This may take a moment. ⏳"
    )
    
    try:
        # Get AI service
        ai_service = get_ai_service()
        
        # Check if provider supports image generation
        if not ai_service.supports_image_generation():
            await status_message.edit_text(
                f"❌ Image generation is not supported with {ai_service.get_provider_name()}\n\n"
                "Please restart the bot and select OpenAI for image generation."
            )
            return
        
        # Generate image
        image_bytes = await ai_service.generate_image(
            prompt=message_text,
            size="1024x1024",
            quality="standard"
        )
        
        # Send the generated image
        await update.message.reply_photo(
            photo=io.BytesIO(image_bytes),
            caption=f"✨ Generated image for: {message_text[:100]}..."
        )
        
        # Delete status message
        await status_message.delete()
        
        logger.info(f"Successfully generated image for user {user.id}")
        
    except Exception as e:
        logger.error(f"Error generating image for user {user.id}: {str(e)}")
        await status_message.edit_text(
            "❌ Sorry, I couldn't generate the image. Please try again with a different prompt."
        )


async def handle_photo_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handle photo messages with captions for image editing or analysis.
    
    Args:
        update: Telegram update object
        context: Telegram context object
    """
    user = update.effective_user
    caption = update.message.caption or ""
    
    logger.info(f"User {user.id} sent a photo with caption: {caption[:100]}")
    
    # Get the largest photo
    photo = update.message.photo[-1]
    
    # Check file size
    if photo.file_size > config.MAX_IMAGE_SIZE_MB * 1024 * 1024:
        await update.message.reply_text(
            f"❌ Image is too large. Maximum size is {config.MAX_IMAGE_SIZE_MB}MB."
        )
        return
    
    # Send "processing" message
    status_message = await update.message.reply_text(
        "🔄 Processing your image... ⏳"
    )
    
    try:
        # Download the photo
        file = await photo.get_file()
        image_bytes = await file.download_as_bytearray()
        
        # Check if this is an analysis request
        if caption.lower().startswith("analyze:"):
            prompt = caption[8:].strip() or "What's in this image? Describe it in detail."
            
            # Get AI service
            ai_service = get_ai_service()
            
            # Analyze the image
            analysis = await ai_service.analyze_image_with_vision(
                image_data=bytes(image_bytes),
                prompt=prompt
            )
            
            await status_message.edit_text(
                f"🔍 **Image Analysis:**\n\n{analysis}",
                parse_mode='Markdown'
            )
            
            logger.info(f"Successfully analyzed image for user {user.id}")
            
        else:
            # Generate edited/variation image
            if not caption:
                await status_message.edit_text(
                    "⚠️ Please provide a caption describing what you want to do with this image.\n\n"
                    "Example: 'Make it look like a watercolor painting'"
                )
                return
            
            # Get AI service
            ai_service = get_ai_service()
            
            # Check if provider supports image generation
            if not ai_service.supports_image_generation():
                await status_message.edit_text(
                    f"❌ Image editing is not supported with {ai_service.get_provider_name()}\n\n"
                    "Please restart the bot and select OpenAI for image generation/editing."
                )
                return
            
            # Generate image variation
            generated_image = await ai_service.generate_image(
                prompt=caption,
                image_data=bytes(image_bytes),
                size="1024x1024"
            )
            
            # Send the generated image
            await update.message.reply_photo(
                photo=io.BytesIO(generated_image),
                caption=f"✨ Edited image: {caption[:100]}..."
            )
            
            # Delete status message
            await status_message.delete()
            
            logger.info(f"Successfully edited image for user {user.id}")
            
    except Exception as e:
        logger.error(f"Error processing image for user {user.id}: {str(e)}")
        await status_message.edit_text(
            "❌ Sorry, I couldn't process your image. Please try again."
        )


async def handle_document_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handle document messages (images sent as files).
    
    Args:
        update: Telegram update object
        context: Telegram context object
    """
    document = update.message.document
    
    # Check if it's an image
    if not document.mime_type or not document.mime_type.startswith('image/'):
        await update.message.reply_text(
            "⚠️ Please send images as photos, not as files."
        )
        return
    
    # Check file size
    if document.file_size > config.MAX_IMAGE_SIZE_MB * 1024 * 1024:
        await update.message.reply_text(
            f"❌ Image is too large. Maximum size is {config.MAX_IMAGE_SIZE_MB}MB."
        )
        return
    
    # Process similar to photo
    await handle_photo_message(update, context)
