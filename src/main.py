"""  
Main entry point for the Telegram bot.
"""

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters
)

from config import config
from src.utils import setup_logger
from src.services import initialize_ai_service
from src.bot import (
    start_command,
    help_command,
    generate_command,
    error_handler,
    handle_text_message,
    handle_photo_message,
    handle_document_message
)

# Set up logger
logger = setup_logger(__name__, config.LOG_FILE, config.LOG_LEVEL)


def select_ai_provider():
    """Prompt user to select AI provider."""
    print("\n" + "=" * 60)
    print("🤖 AI PROVIDER SELECTION")
    print("=" * 60)
    
    # Get available providers
    available_providers = config.get_available_providers()
    
    if not available_providers:
        print("\n❌ No AI providers configured!")
        print("\nPlease configure at least one provider in your .env file:")
        print("  • OpenAI: Set OPENAI_API_KEY")
        print("  • Gemini: Set GEMINI_API_KEY")
        print("\nGet your API keys:")
        print("  • OpenAI: https://platform.openai.com/api-keys")
        print("  • Gemini: https://aistudio.google.com/app/apikey")
        return None
    
    print(f"\n✅ Available providers: {', '.join(p.upper() for p in available_providers)}\n")
    
    # Show provider capabilities
    print("Provider Capabilities:")
    print("-" * 60)
    if "openai" in available_providers:
        print("  🔵 OPENAI:")
        print("     ✅ Image Generation (DALL-E 3)")
        print("     ✅ Image Editing (DALL-E 2)")
        print("     ✅ Image Analysis (GPT-4o Vision)")
        print("     💰 Paid (~$0.04-0.08 per image)")
    
    if "gemini" in available_providers:
        print("\n  🟢 GEMINI:")
        print("     ❌ Image Generation (not supported)")
        print("     ❌ Image Editing (not supported)")
        print("     ✅ Image Analysis (Gemini Vision)")
        print("     🆓 FREE (within limits)")
    
    print("-" * 60)
    
    # If only one provider available, use it
    if len(available_providers) == 1:
        provider = available_providers[0]
        print(f"\n⚡ Only one provider available. Using: {provider.upper()}")
        return provider
    
    # Prompt user to select
    while True:
        print("\nWhich AI provider would you like to use?")
        for i, provider in enumerate(available_providers, 1):
            print(f"  {i}. {provider.upper()}")
        
        choice = input("\nEnter your choice (1 or 2): ").strip()
        
        if choice == "1" and len(available_providers) >= 1:
            return available_providers[0]
        elif choice == "2" and len(available_providers) >= 2:
            return available_providers[1]
        elif choice.lower() in available_providers:
            return choice.lower()
        else:
            print("❌ Invalid choice. Please try again.")


def main():
    """Main function to run the bot."""
    try:
        # Setup directories first
        config.setup_directories()
        
        # Select AI provider
        provider = select_ai_provider()
        if not provider:
            return
        
        # Set the selected provider
        config.set_provider(provider)
        logger.info(f"Selected AI provider: {provider.upper()}")
        
        # Validate configuration
        config.validate()
        
        # Initialize AI service with selected provider
        initialize_ai_service()
        logger.info(f"AI service initialized with {provider.upper()}")
        
        logger.info("Starting Telegram bot...")
        logger.info(f"Bot name: {config.BOT_NAME}")
        
        # Create application
        application = Application.builder().token(config.TELEGRAM_BOT_TOKEN).build()
        
        # Register command handlers
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("generate", generate_command))
        
        # Register message handlers
        application.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text_message)
        )
        application.add_handler(
            MessageHandler(filters.PHOTO, handle_photo_message)
        )
        application.add_handler(
            MessageHandler(filters.Document.IMAGE, handle_document_message)
        )
        
        # Register error handler
        application.add_error_handler(error_handler)
        
        logger.info("Bot handlers registered successfully")
        logger.info("Bot is now running. Press Ctrl+C to stop.")
        
        # Start the bot
        application.run_polling(allowed_updates=["message"])
        
    except ValueError as e:
        logger.error(f"Configuration error: {str(e)}")
        logger.error("Please check your .env file and ensure all required variables are set.")
        return
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        raise


if __name__ == "__main__":
    main()
