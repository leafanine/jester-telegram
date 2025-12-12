# Quick Start Guide

## Initial Setup

Follow these steps to get your Telegram bot up and running:

### 1. Install uv (if not already installed)

```powershell
pip install uv
```

### 2. Create Virtual Environment

```powershell
uv venv
```

### 3. Activate Virtual Environment

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```powershell
uv pip install -r requirements.txt
```

### 5. Configure Environment Variables

1. Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

2. Edit `.env` and add your credentials:

   - **TELEGRAM_BOT_TOKEN**: Get this from [@BotFather](https://t.me/botfather) on Telegram

     - Send `/newbot` to BotFather
     - Follow the prompts to create your bot
     - Copy the token provided

   - **OPENAI_API_KEY**: Get this from [OpenAI Platform](https://platform.openai.com/api-keys)
     - Sign up/login to OpenAI
     - Navigate to API Keys section
     - Create a new API key
     - Copy the key

### 6. Run the Bot

```powershell
uv run python src/main.py
```

Or if you've activated the virtual environment:

```powershell
python src/main.py
```

## Getting Your Telegram Bot Token

1. Open Telegram and search for [@BotFather](https://t.me/botfather)
2. Send `/newbot` command
3. Choose a name for your bot (e.g., "Jester Image Generator")
4. Choose a username for your bot (must end in 'bot', e.g., "jester_image_gen_bot")
5. BotFather will provide you with a token - copy this to your `.env` file

## Getting Your OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to [API Keys](https://platform.openai.com/api-keys)
4. Click "Create new secret key"
5. Copy the key and paste it into your `.env` file

**Note**: OpenAI API is not free, but new accounts get some free credits. Check [OpenAI Pricing](https://openai.com/pricing) for details.

## Testing the Bot

1. Once the bot is running, open Telegram
2. Search for your bot by username
3. Send `/start` to begin
4. Try these commands:
   - Send a text prompt: "A beautiful mountain landscape"
   - Send an image with caption: "Make this look like a painting"
   - Send an image with caption: "analyze: What's in this image?"

## Troubleshooting

### "TELEGRAM_BOT_TOKEN is not set"

- Make sure you've created a `.env` file (not `.env.example`)
- Ensure the token is correctly copied without extra spaces

### "OPENAI_API_KEY is not set"

- Make sure you've added your OpenAI API key to `.env`
- Verify the key is valid and active

### Import errors

- Make sure you've activated the virtual environment
- Run `uv pip install -r requirements.txt` again

### Bot not responding

- Check that the bot is running without errors
- Verify your Telegram bot token is correct
- Ensure you've started a chat with the bot on Telegram

## Development

### Run Tests

```powershell
uv run pytest
```

### Format Code

```powershell
uv run black src/ tests/
```

### Type Checking

```powershell
uv run mypy src/
```

## Project Structure

```
jester-telegram/
├── src/
│   ├── bot/                    # Telegram bot handlers
│   │   ├── handlers.py         # Command handlers (/start, /help, etc.)
│   │   └── message_handler.py  # Message and photo handlers
│   ├── services/               # Business logic
│   │   └── openai_service.py   # OpenAI API integration
│   ├── utils/                  # Utility functions
│   │   └── logger.py           # Logging configuration
│   └── main.py                 # Entry point
├── config/                     # Configuration
│   └── settings.py             # App settings
├── tests/                      # Unit tests
├── logs/                       # Log files (created automatically)
├── temp/                       # Temporary files (created automatically)
├── .env                        # Your environment variables (create this!)
├── .env.example                # Template for .env
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## Next Steps

- Customize the bot messages in `src/bot/handlers.py`
- Adjust image generation parameters in `src/services/openai_service.py`
- Add rate limiting or user management features
- Deploy to a server for 24/7 operation

Enjoy your image generation bot! 🎨✨
