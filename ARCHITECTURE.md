# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Telegram User                          │
│                    (Sends messages/images)                  │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                   Telegram Bot API                          │
│              (Receives updates via polling)                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    src/main.py                              │
│              (Application Entry Point)                      │
│  • Initializes bot                                          │
│  • Registers handlers                                       │
│  • Starts polling                                           │
└────────────────────┬────────────────────────────────────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
         ▼                       ▼
┌──────────────────┐    ┌──────────────────┐
│  Command Handler │    │ Message Handler  │
│  (handlers.py)   │    │(message_handler) │
├──────────────────┤    ├──────────────────┤
│ • /start         │    │ • Text messages  │
│ • /help          │    │ • Photo messages │
│ • /generate      │    │ • Documents      │
│ • Error handler  │    │ • Image analysis │
└────────┬─────────┘    └────────┬─────────┘
         │                       │
         └───────────┬───────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              src/services/openai_service.py                 │
│                  (OpenAI Integration)                       │
├─────────────────────────────────────────────────────────────┤
│ • generate_image()          - DALL-E 3 text-to-image       │
│ • _generate_with_image()    - DALL-E 2 image editing       │
│ • analyze_image_with_vision() - GPT-4o Vision analysis     │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│                    OpenAI API                               │
│  • DALL-E 3 (Image Generation)                             │
│  • DALL-E 2 (Image Editing)                                │
│  • GPT-4o (Vision Analysis)                                │
└─────────────────────────────────────────────────────────────┘
```

## Data Flow

### 1. Text-to-Image Generation

```
User sends text
    ↓
handle_text_message()
    ↓
openai_service.generate_image(prompt)
    ↓
DALL-E 3 API
    ↓
Download generated image
    ↓
Send image back to user
```

### 2. Image Editing

```
User sends image + caption
    ↓
handle_photo_message()
    ↓
Download user's image
    ↓
openai_service.generate_image(prompt, image_data)
    ↓
DALL-E 2 API (edit mode)
    ↓
Download edited image
    ↓
Send image back to user
```

### 3. Image Analysis

```
User sends image + "analyze: <question>"
    ↓
handle_photo_message()
    ↓
Download user's image
    ↓
openai_service.analyze_image_with_vision(image_data, prompt)
    ↓
GPT-4o Vision API
    ↓
Get text analysis
    ↓
Send analysis back to user
```

## Component Responsibilities

### **src/main.py**

- Application initialization
- Handler registration
- Bot lifecycle management

### **src/bot/handlers.py**

- Command processing (/start, /help, /generate)
- Welcome messages
- Help documentation
- Error handling

### **src/bot/message_handler.py**

- Text message processing
- Photo/image handling
- File validation
- User feedback (status messages)

### **src/services/openai_service.py**

- OpenAI API client management
- Image generation logic
- Image editing logic
- Vision analysis logic
- Error handling for API calls

### **config/settings.py**

- Environment variable loading
- Configuration validation
- Directory setup
- Constants management

### **src/utils/logger.py**

- Colored console logging
- File logging
- Log level management

## Configuration Flow

```
.env file
    ↓
config/settings.py (loads with python-dotenv)
    ↓
Config class (validates and provides settings)
    ↓
Used by all modules
```

## Error Handling Strategy

```
User Action
    ↓
Try: Process request
    ↓
Catch: Exception
    ↓
Log error (logger)
    ↓
Send user-friendly message
    ↓
Continue bot operation
```

## Logging Strategy

- **Console**: Colored output for development
- **File**: Persistent logs in `logs/bot.log`
- **Levels**: DEBUG, INFO, WARNING, ERROR, CRITICAL

## Security Considerations

1. **API Keys**: Stored in `.env` (not committed to git)
2. **File Size Validation**: Prevents large file uploads
3. **Format Validation**: Only allows specific image formats
4. **Error Messages**: Don't expose sensitive information
5. **Rate Limiting**: Configurable per-user limits

## Scalability Considerations

### Current Implementation

- Single-threaded polling
- In-memory processing
- No persistence

### Future Enhancements

- **Webhooks**: Replace polling for better performance
- **Database**: Store user preferences and history
- **Queue System**: Handle multiple requests concurrently
- **Caching**: Cache common requests
- **Load Balancing**: Multiple bot instances

## Dependencies

### Core

- `python-telegram-bot` - Telegram Bot API wrapper
- `openai` - OpenAI API client
- `python-dotenv` - Environment management

### Image Processing

- `Pillow` - Image manipulation
- `aiohttp` - Async HTTP requests

### Development

- `pytest` - Testing
- `black` - Code formatting
- `mypy` - Type checking
- `colorlog` - Colored logging

## File Structure Details

```
jester-telegram/
├── .env                    # Your API keys (DO NOT COMMIT)
├── .env.example            # Template for .env
├── .gitignore              # Git ignore rules
├── .venv/                  # Virtual environment (uv)
├── requirements.txt        # Python dependencies
├── pyproject.toml          # Tool configurations
├── verify_setup.py         # Setup verification
├── README.md               # Project overview
├── QUICKSTART.md           # Setup instructions
├── PROJECT_SUMMARY.md      # This file
│
├── config/
│   ├── __init__.py
│   └── settings.py         # Configuration management
│
├── src/
│   ├── __init__.py
│   ├── main.py             # Entry point
│   │
│   ├── bot/
│   │   ├── __init__.py
│   │   ├── handlers.py     # Command handlers
│   │   └── message_handler.py  # Message handlers
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── openai_service.py   # OpenAI integration
│   │
│   └── utils/
│       ├── __init__.py
│       └── logger.py       # Logging utilities
│
├── tests/
│   ├── __init__.py
│   └── test_openai_service.py  # Unit tests
│
├── logs/                   # Log files (auto-created)
└── temp/                   # Temporary files (auto-created)
```

## Environment Variables

| Variable                         | Required | Default                  | Description                             |
| -------------------------------- | -------- | ------------------------ | --------------------------------------- |
| `TELEGRAM_BOT_TOKEN`             | ✅ Yes   | -                        | Your Telegram bot token from @BotFather |
| `OPENAI_API_KEY`                 | ✅ Yes   | -                        | Your OpenAI API key                     |
| `OPENAI_MODEL`                   | ❌ No    | `gpt-4o`                 | OpenAI model for vision                 |
| `BOT_NAME`                       | ❌ No    | `Jester Image Generator` | Bot display name                        |
| `MAX_IMAGE_SIZE_MB`              | ❌ No    | `10`                     | Maximum image size in MB                |
| `ALLOWED_IMAGE_FORMATS`          | ❌ No    | `jpg,jpeg,png,webp`      | Allowed image formats                   |
| `LOG_LEVEL`                      | ❌ No    | `INFO`                   | Logging level                           |
| `LOG_FILE`                       | ❌ No    | `logs/bot.log`           | Log file path                           |
| `MAX_REQUESTS_PER_USER_PER_HOUR` | ❌ No    | `10`                     | Rate limit                              |

## Testing

Run tests with:

```bash
uv run pytest
```

Run specific test:

```bash
uv run pytest tests/test_openai_service.py
```

With coverage:

```bash
uv run pytest --cov=src tests/
```

## Development Workflow

1. **Make changes** to code
2. **Format code**: `uv run black src/ tests/`
3. **Check types**: `uv run mypy src/`
4. **Run tests**: `uv run pytest`
5. **Test manually** with bot
6. **Commit changes**

## Deployment Checklist

- [ ] Set production API keys
- [ ] Configure rate limiting
- [ ] Set up monitoring/logging
- [ ] Configure error notifications
- [ ] Set up database (if needed)
- [ ] Configure webhooks (instead of polling)
- [ ] Set up SSL certificate (for webhooks)
- [ ] Configure auto-restart on failure
- [ ] Set up backup strategy
- [ ] Monitor API costs

---

This architecture is designed to be:

- **Modular**: Easy to add new features
- **Testable**: Clear separation of concerns
- **Maintainable**: Well-organized and documented
- **Scalable**: Can be extended for production use
