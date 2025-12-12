"""
Setup verification script.
Run this to verify your environment is configured correctly.
"""

import sys
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.11 or higher."""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 11:
        print(f"✅ Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python version {version.major}.{version.minor} is too old. Need 3.11+")
        return False


def check_env_file():
    """Check if .env file exists."""
    env_path = Path(__file__).parent / ".env"
    if env_path.exists():
        print("✅ .env file exists")
        return True
    else:
        print("❌ .env file not found. Copy .env.example to .env and configure it.")
        return False


def check_dependencies():
    """Check if required dependencies are installed."""
    required = [
        "telegram",
        "openai",
        "dotenv",
        "PIL",
        "aiohttp",
        "colorlog"
    ]
    
    missing = []
    for package in required:
        try:
            if package == "dotenv":
                __import__("dotenv")
            elif package == "telegram":
                __import__("telegram")
            else:
                __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            print(f"❌ {package} is NOT installed")
            missing.append(package)
    
    return len(missing) == 0


def check_directories():
    """Check if required directories exist."""
    base_dir = Path(__file__).parent
    dirs = ["logs", "temp"]
    
    for dir_name in dirs:
        dir_path = base_dir / dir_name
        if not dir_path.exists():
            dir_path.mkdir(exist_ok=True)
            print(f"✅ Created {dir_name}/ directory")
        else:
            print(f"✅ {dir_name}/ directory exists")
    
    return True


def check_env_variables():
    """Check if required environment variables are set."""
    try:
        from dotenv import load_dotenv
        import os
        
        env_path = Path(__file__).parent / ".env"
        load_dotenv(env_path)
        
        required_vars = ["TELEGRAM_BOT_TOKEN", "OPENAI_API_KEY"]
        missing = []
        
        for var in required_vars:
            value = os.getenv(var)
            if value and value != f"your_{var.lower()}_here":
                print(f"✅ {var} is set")
            else:
                print(f"❌ {var} is NOT set or still has placeholder value")
                missing.append(var)
        
        return len(missing) == 0
    except Exception as e:
        print(f"❌ Error checking environment variables: {e}")
        return False


def main():
    """Run all checks."""
    print("=" * 60)
    print("Jester Telegram Bot - Setup Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        (".env File", check_env_file),
        ("Dependencies", check_dependencies),
        ("Directories", check_directories),
        ("Environment Variables", check_env_variables)
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n--- {name} ---")
        result = check_func()
        results.append(result)
    
    print("\n" + "=" * 60)
    if all(results):
        print("✅ All checks passed! You're ready to run the bot.")
        print("\nRun the bot with:")
        print("  uv run python src/main.py")
        print("\nOr activate the virtual environment first:")
        print("  .venv\\Scripts\\activate")
        print("  python src/main.py")
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("\nRefer to QUICKSTART.md for detailed setup instructions.")
    print("=" * 60)


if __name__ == "__main__":
    main()
