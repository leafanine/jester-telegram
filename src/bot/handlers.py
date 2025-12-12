"""
Telegram bot command handlers.
"""

from telegram import Update
from telegram.ext import ContextTypes

from config import config
from src.utils import setup_logger

logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handle the /start command.
    
    Args:
        update: Telegram update object
        context: Telegram context object
    """
    user = update.effective_user
    logger.info(f"User {user.id} ({user.username}) started the bot")
    
    # Get AI provider info
    from src.services import get_ai_service
    try:
        ai_service = get_ai_service()
        provider_name = ai_service.get_provider_name()
        supports_generation = ai_service.supports_image_generation()
    except Exception:
        provider_name = "Not initialized"
        supports_generation = False
    
    capabilities = ""
    if supports_generation:
        capabilities = "✅ Image Generation\\n✅ Image Editing\\n✅ Image Analysis"
    else:
        capabilities = "❌ Image Generation (not supported)\\n❌ Image Editing (not supported)\\n✅ Image Analysis"
    
    welcome_message = f"""
🎨 **Welcome to {config.BOT_NAME}!** 🎨

**Current AI Provider:** {provider_name}

**Capabilities:**
{capabilities}

**How to use:**
1. Send me a text prompt to generate an image (OpenAI only)
2. Send me an image with a caption to edit it (OpenAI only)
3. Send me an image with "analyze: <question>" to analyze it
4. Use commands below for more options

**Commands:**
/start - Show this welcome message
/help - Get detailed help
/generate - Generate an image from text prompt (OpenAI only)

**Example:**
• Text: "A futuristic city at sunset with flying cars"
• Image + caption: "Make this photo look like a Van Gogh painting"
• Image + caption: "analyze: What's in this image?"

Let's create something amazing! 🚀
    """
    
    await update.message.reply_text(
        welcome_message,
        parse_mode='Markdown'
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handle the /help command.
    
    Args:
        update: Telegram update object
        context: Telegram context object
    """
    logger.info(f"User {update.effective_user.id} requested help")
    
    help_message = """
📖 **Help & Instructions** 📖

**Image Generation Methods:**

1️⃣ **Text to Image:**
   - Send a text prompt describing the image you want
   - Example: "A serene mountain landscape at dawn"

2️⃣ **Image Editing:**
   - Send an image with a caption
   - The caption should describe what changes you want
   - Example: Send a photo with caption "Make it look cyberpunk"

3️⃣ **Image Analysis:**
   - Send an image with caption starting with "analyze:"
   - Example: "analyze: What's in this image?"

**Tips for Better Results:**
✅ Be specific and descriptive
✅ Mention style, mood, colors, and details
✅ Use clear, high-quality images for editing
✅ Keep prompts under 1000 characters

**Limitations:**
- Maximum image size: {max_size}MB
- Supported formats: {formats}
- Rate limit: {rate_limit} requests per hour

**Commands:**
/start - Welcome message
/help - This help message
/generate - Generate image from prompt

Need more help? Contact the bot administrator.
    """.format(
        max_size=config.MAX_IMAGE_SIZE_MB,
        formats=", ".join(config.ALLOWED_IMAGE_FORMATS),
        rate_limit=config.MAX_REQUESTS_PER_USER_PER_HOUR
    )
    
    await update.message.reply_text(
        help_message,
        parse_mode='Markdown'
    )


async def generate_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handle the /generate command.
    
    Args:
        update: Telegram update object
        context: Telegram context object
    """
    logger.info(f"User {update.effective_user.id} used /generate command")
    
    # Get the prompt from command arguments
    if not context.args:
        await update.message.reply_text(
            "⚠️ Please provide a prompt after the command.\n\n"
            "Example: `/generate A beautiful sunset over the ocean`",
            parse_mode='Markdown'
        )
        return
    
    prompt = " ".join(context.args)
    
    # Import here to avoid circular imports
    from .message_handler import handle_text_message
    
    # Process the generation request
    await handle_text_message(update, context, prompt)


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handle errors in the bot.
    
    Args:
        update: Telegram update object
        context: Telegram context object
    """
    logger.error(f"Update {update} caused error {context.error}")
    
    if update and update.effective_message:
        await update.effective_message.reply_text(
            "❌ An error occurred while processing your request. "
            "Please try again later or contact support."
        )
