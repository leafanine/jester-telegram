# Jester Telegram Bot

A Telegram bot for generating images using ChatGPT's API. Users can send images with prompts to generate new images.

## Features

- Image generation using ChatGPT API
- Telegram bot integration
- Image processing and manipulation
- User-friendly command interface

## Setup

### Prerequisites

- Python 3.11+
- uv (for virtual environment management)
- Telegram Bot Token
- OpenAI API Key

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
   - Add your Telegram Bot Token
   - Add your OpenAI API Key

4. Run the bot:

```bash
uv run python src/main.py
```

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
