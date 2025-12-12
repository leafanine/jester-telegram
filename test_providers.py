"""
Test script to verify API key configuration.
"""

import os
from dotenv import load_dotenv

load_dotenv()

print("=" * 60)
print("🔍 CHECKING API KEY CONFIGURATION")
print("=" * 60)

# Check Telegram
telegram_token = os.getenv("TELEGRAM_BOT_TOKEN")
if telegram_token and telegram_token != "your_telegram_bot_token_here":
    print("✅ Telegram Bot Token: Configured")
else:
    print("❌ Telegram Bot Token: NOT configured")

# Check OpenAI
openai_key = os.getenv("OPENAI_API_KEY")
if openai_key and openai_key != "your_openai_api_key_here":
    print("✅ OpenAI API Key: Configured")
    print(f"   Model: {os.getenv('OPENAI_MODEL', 'gpt-4o')}")
else:
    print("❌ OpenAI API Key: NOT configured")

# Check Gemini
gemini_key = os.getenv("GEMINI_API_KEY")
if gemini_key and gemini_key != "your_gemini_api_key_here":
    print("✅ Gemini API Key: Configured")
    print(f"   Model: {os.getenv('GEMINI_MODEL', 'gemini-1.5-flash')}")
else:
    print("❌ Gemini API Key: NOT configured")

print("=" * 60)

# Count configured providers
providers = []
if openai_key and openai_key != "your_openai_api_key_here":
    providers.append("OpenAI")
if gemini_key and gemini_key != "your_gemini_api_key_here":
    providers.append("Gemini")

if providers:
    print(f"\n✅ {len(providers)} provider(s) configured: {', '.join(providers)}")
    print("\nYou can run the bot with: python src/main.py")
else:
    print("\n❌ No providers configured!")
    print("\nPlease add at least one API key to your .env file:")
    print("  • OpenAI: https://platform.openai.com/api-keys")
    print("  • Gemini: https://aistudio.google.com/app/apikey")

print("=" * 60)
