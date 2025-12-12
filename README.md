# Jester Telegram Bot

A Telegram bot for generating and analyzing images using AI. **Now supports both OpenAI and Google Gemini!**

## ✨ Key Features

- 🎨 **Image Generation** (OpenAI DALL-E 3)
- ✏️ **Image Editing** (OpenAI DALL-E 2)
- 🔍 **Image Analysis** (OpenAI GPT-4o Vision or Gemini Vision)
- 🔄 **Dual Provider Support** - Choose between OpenAI or Gemini at startup
- 🆓 **FREE Option** - Use Gemini for image analysis at no cost
- 💰 **Paid Option** - Use OpenAI for full features including image generation

## Setup

### Prerequisites

- Python 3.11+
- uv (for virtual environment management)
- Telegram Bot Token (from [@BotFather](https://t.me/botfather))
- At least one AI provider:
  - **OpenAI API Key** (for image generation + analysis) - Paid
  - **Gemini API Key** (for image analysis only) - FREE

### Installation

1. Install uv if you haven't already:

```bash
pip install uv
```

2. Create virtual environment and install dependencies:

```bash
uv venv
uv pip install -r requirements.txt
```

3. Configure environment variables:

   - Copy `.env.example` to `.env`
   - Add your Telegram Bot Token (required)
   - Add at least one AI provider key:
     - **OpenAI**: Get from [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
     - **Gemini**: Get from [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey) (FREE!)

4. Test your configuration:

```bash
python test_providers.py
```

5. Run the bot:

```bash
python src/main.py
```

6. Select your AI provider when prompted:
   - Choose **OpenAI** for full features (image generation + analysis)
   - Choose **Gemini** for FREE image analysis

## Documentation

- **[DUAL_PROVIDER_GUIDE.md](DUAL_PROVIDER_GUIDE.md)** - Complete guide for using both providers
- **[QUICKSTART.md](QUICKSTART.md)** - Quick setup guide
- **[TESTING.md](TESTING.md)** - Testing instructions
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Feature overview
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical architecture

## Project Structure

```
jester-telegram/
├── src/
│   ├── bot/              # Telegram bot handlers
│   ├── services/         # Business logic
│   ├── utils/            # Utility functions
│   └── main.py           # Entry point
├── config/               # Configuration files
├── tests/                # Test files
├── .env.example          # Environment variables template
├── requirements.txt      # Python dependencies
└── README.md
```

## Usage

1. Start a chat with your bot on Telegram
2. Send `/start` to begin
3. Send an image with a prompt to generate a new image
4. Wait for the bot to process and return the generated image

## Commands

- `/start` - Start the bot
- `/help` - Show help message
- `/generate` - Generate image with prompt

## License

MIT
