# Testing the Dual Provider Setup

## Quick Test Script

This script helps you verify that both providers are configured correctly.

```python
# test_providers.py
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
```

## Run the Test

```powershell
python test_providers.py
```

## Expected Output (Both Configured)

```
============================================================
🔍 CHECKING API KEY CONFIGURATION
============================================================
✅ Telegram Bot Token: Configured
✅ OpenAI API Key: Configured
   Model: gpt-4o
✅ Gemini API Key: Configured
   Model: gemini-1.5-flash
============================================================

✅ 2 provider(s) configured: OpenAI, Gemini

You can run the bot with: python src/main.py
============================================================
```

## Expected Output (Only Gemini)

```
============================================================
🔍 CHECKING API KEY CONFIGURATION
============================================================
✅ Telegram Bot Token: Configured
❌ OpenAI API Key: NOT configured
✅ Gemini API Key: Configured
   Model: gemini-1.5-flash
============================================================

✅ 1 provider(s) configured: Gemini

You can run the bot with: python src/main.py
============================================================
```

## What to Do Next

### If Both Are Configured:

1. Run the bot: `python src/main.py`
2. Choose your preferred provider when prompted
3. Test the bot on Telegram

### If Only One Is Configured:

1. The bot will automatically use that provider
2. You can add the other provider later if needed

### If None Are Configured:

1. Get API keys from the links shown
2. Add them to your `.env` file
3. Run the test again

## Testing on Telegram

### Test Image Analysis (Works with Both)

1. Start your bot
2. Send `/start`
3. Send any image with caption: `analyze: What's in this image?`
4. Both providers should work!

### Test Image Generation (OpenAI Only)

1. Make sure you selected OpenAI
2. Send: `A beautiful sunset over mountains`
3. Wait for the generated image

### Test Image Editing (OpenAI Only)

1. Make sure you selected OpenAI
2. Send an image with caption: `Make it look artistic`
3. Wait for the edited image

## Comparing Providers

Try the same image analysis with both providers to see the difference:

1. Run bot with OpenAI
2. Send image + "analyze: Describe this image in detail"
3. Note the response

4. Restart bot with Gemini
5. Send same image + "analyze: Describe this image in detail"
6. Compare responses!

## Tips

- **Gemini** is great for learning and testing (it's free!)
- **OpenAI** is better when you need image generation
- You can switch between them anytime by restarting the bot
- Both providers give good image analysis results

---

Happy testing! 🧪✨
