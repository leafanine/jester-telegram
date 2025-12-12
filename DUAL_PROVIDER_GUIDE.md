# Dual AI Provider Support - Setup Guide

## 🎉 New Feature: Choose Your AI Provider!

Your Telegram bot now supports **both OpenAI and Google Gemini**! You can choose which one to use each time you start the bot.

## Provider Comparison

| Feature              | OpenAI                      | Gemini                          |
| -------------------- | --------------------------- | ------------------------------- |
| **Image Generation** | ✅ DALL-E 3                 | ❌ Not supported                |
| **Image Editing**    | ✅ DALL-E 2                 | ❌ Not supported                |
| **Image Analysis**   | ✅ GPT-4o Vision            | ✅ Gemini Vision                |
| **Cost**             | 💰 Paid (~$0.04-0.08/image) | 🆓 FREE (15 RPM, 1M tokens/day) |
| **Quality**          | ⭐⭐⭐⭐⭐ Excellent        | ⭐⭐⭐⭐ Very Good              |

## Quick Setup

### 1. Get Your API Keys

#### For OpenAI (Image Generation + Analysis):

1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key

#### For Gemini (Image Analysis Only - FREE):

1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click "Create API key"
4. Copy the key

### 2. Configure .env File

Open `.env` and add your API keys:

```bash
# Telegram Bot Token (required)
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here

# OpenAI (optional - for image generation)
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o

# Gemini (optional - for FREE image analysis)
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-1.5-flash
```

**Note:** You can configure one or both providers. The bot will show you which ones are available when you start it.

### 3. Run the Bot

```powershell
uv run python src/main.py
```

Or with activated venv:

```powershell
.venv\Scripts\activate
python src/main.py
```

### 4. Select Your Provider

When you start the bot, you'll see:

```
============================================================
🤖 AI PROVIDER SELECTION
============================================================

✅ Available providers: OPENAI, GEMINI

Provider Capabilities:
------------------------------------------------------------
  🔵 OPENAI:
     ✅ Image Generation (DALL-E 3)
     ✅ Image Editing (DALL-E 2)
     ✅ Image Analysis (GPT-4o Vision)
     💰 Paid (~$0.04-0.08 per image)

  🟢 GEMINI:
     ❌ Image Generation (not supported)
     ❌ Image Editing (not supported)
     ✅ Image Analysis (Gemini Vision)
     🆓 FREE (within limits)
------------------------------------------------------------

Which AI provider would you like to use?
  1. OPENAI
  2. GEMINI

Enter your choice (1 or 2):
```

## Usage Examples

### With OpenAI (Full Features)

**Text-to-Image:**

```
User: "A futuristic city at sunset with flying cars"
Bot: [Generates and sends image]
```

**Image Editing:**

```
User: [Sends photo] + "Make this look like a Van Gogh painting"
Bot: [Generates edited image]
```

**Image Analysis:**

```
User: [Sends photo] + "analyze: What's in this image?"
Bot: [Provides detailed description]
```

### With Gemini (Image Analysis Only - FREE!)

**Image Analysis:**

```
User: [Sends photo] + "analyze: What's in this image?"
Bot: [Provides detailed description using Gemini Vision]
```

**Text-to-Image (Not Supported):**

```
User: "A futuristic city"
Bot: ❌ Image generation is not supported with GEMINI

Please restart the bot and select OpenAI for image generation.
```

## Cost Considerations

### OpenAI Pricing

- **DALL-E 3**: ~$0.04-0.08 per image (1024x1024)
- **DALL-E 2**: ~$0.02 per image (1024x1024)
- **GPT-4o Vision**: ~$0.01 per request
- New accounts get **$5 free credits**
- Monitor usage: https://platform.openai.com/usage

### Gemini Pricing

- **FREE Tier**:
  - 15 requests per minute
  - 1 million tokens per day
  - 1,500 requests per day
- **No credit card required**
- Perfect for personal use and testing!

## Recommendations

### Use OpenAI if:

- ✅ You need image generation
- ✅ You need image editing
- ✅ You want the highest quality results
- ✅ You're okay with paying per image

### Use Gemini if:

- ✅ You only need image analysis
- ✅ You want a FREE solution
- ✅ You're testing or learning
- ✅ You have moderate usage (within free tier limits)

### Best of Both Worlds:

Configure **both** API keys and switch between them as needed:

- Use **Gemini** for image analysis (free)
- Use **OpenAI** when you need to generate images (paid)

## Switching Providers

To switch providers, simply:

1. Stop the bot (Ctrl+C)
2. Run it again: `python src/main.py`
3. Choose a different provider when prompted

## Troubleshooting

### "No AI providers configured!"

- Make sure you've added at least one API key to `.env`
- Check that the key doesn't have the placeholder value

### "Image generation is not supported with GEMINI"

- This is expected - Gemini doesn't support image generation
- Restart the bot and select OpenAI for image generation
- Or use Gemini only for image analysis

### Provider not showing up

- Verify the API key is correctly set in `.env`
- Make sure there are no extra spaces
- Check that the key is valid

### Import errors

```powershell
# Reinstall dependencies
uv pip install -r requirements.txt
```

## Advanced Configuration

### Environment Variables

```bash
# AI Provider Configuration
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o              # or gpt-4-vision-preview

GEMINI_API_KEY=AIza...
GEMINI_MODEL=gemini-1.5-flash    # or gemini-1.5-pro

# Bot Settings
BOT_NAME=Jester Image Generator
MAX_IMAGE_SIZE_MB=10
ALLOWED_IMAGE_FORMATS=jpg,jpeg,png,webp

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/bot.log

# Rate Limiting
MAX_REQUESTS_PER_USER_PER_HOUR=10
```

### Gemini Models

- `gemini-1.5-flash` - Faster, good for most tasks (recommended)
- `gemini-1.5-pro` - More capable, slower

### OpenAI Models

- `gpt-4o` - Latest multimodal model (recommended)
- `gpt-4-vision-preview` - Previous vision model

## Features

### Automatic Provider Detection

The bot automatically detects which providers you've configured and only shows available options.

### Capability Checking

The bot knows what each provider can do and will inform users if they try to use an unsupported feature.

### Smart Error Messages

If a user tries to generate an image with Gemini, they get a helpful message explaining the limitation and how to switch providers.

### Provider Info in Welcome Message

The `/start` command shows which provider is currently active and what it can do.

## Development

### Adding a New Provider

To add support for another AI provider:

1. Create a new service file: `src/services/your_provider_service.py`
2. Implement the required methods:
   - `generate_image()`
   - `analyze_image_with_vision()`
3. Update `src/services/ai_service.py` to include your provider
4. Add configuration to `config/settings.py`
5. Update `.env.example`

### Testing

```powershell
# Run tests
uv run pytest

# Test with specific provider
# Set AI_PROVIDER in test setup
```

## Support

For issues or questions:

1. Check this guide
2. Review `QUICKSTART.md` for basic setup
3. Check `ARCHITECTURE.md` for technical details
4. Review logs in `logs/bot.log`

---

**Enjoy your dual-provider Telegram bot!** 🚀

Choose the provider that fits your needs and budget. You can always switch between them! 🎨✨
