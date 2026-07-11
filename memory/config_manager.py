import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def get_base_dir() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys.executable).parent
    return Path(__file__).resolve().parent.parent


BASE_DIR    = get_base_dir()
CONFIG_DIR  = BASE_DIR / "config"
CONFIG_FILE = CONFIG_DIR / "api_keys.json"
ENV_FILE = BASE_DIR / ".env"

# Load environment variables from .env file
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)


def ensure_config_dir() -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)


def config_exists() -> bool:
    return CONFIG_FILE.exists() or ENV_FILE.exists()


def save_api_keys(gemini_api_key: str, openrouter_api_key: str = "") -> None:
    ensure_config_dir()
    
    # Save to .env file
    env_lines = []
    if ENV_FILE.exists():
        env_lines = ENV_FILE.read_text(encoding="utf-8").splitlines()
    
    updated_lines = []
    gemini_found = False
    openrouter_found = False
    
    for line in env_lines:
        stripped = line.strip()
        if stripped.startswith("#") or "=" not in stripped:
            updated_lines.append(line)
            continue
        
        key, value = stripped.split("=", 1)
        key = key.strip()
        if key == "GEMINI_API_KEY":
            updated_lines.append(f"GEMINI_API_KEY={gemini_api_key.strip()}")
            gemini_found = True
        elif key == "OPENROUTER_API_KEY":
            updated_lines.append(f"OPENROUTER_API_KEY={openrouter_api_key.strip()}")
            openrouter_found = True
        else:
            updated_lines.append(line)
    
    if not gemini_found:
        updated_lines.append(f"GEMINI_API_KEY={gemini_api_key.strip()}")
    if not openrouter_found and openrouter_api_key.strip():
        updated_lines.append(f"OPENROUTER_API_KEY={openrouter_api_key.strip()}")
    
    ENV_FILE.write_text("\n".join(updated_lines), encoding="utf-8")
    
    # Also save to api_keys.json for backward compatibility
    data: dict = {}
    if CONFIG_FILE.exists():
        try:
            data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception:
            data = {}

    data["gemini_api_key"] = gemini_api_key.strip()
    if openrouter_api_key.strip():
        data["openrouter_api_key"] = openrouter_api_key.strip()

    CONFIG_FILE.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8"
    )


def load_api_keys() -> dict:
    keys = {}
    
    # First try to load from environment variables (from .env)
    gemini_key = os.getenv("GEMINI_API_KEY")
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    
    if gemini_key:
        keys["gemini_api_key"] = gemini_key
    if openrouter_key:
        keys["openrouter_api_key"] = openrouter_key
    
    # Then fallback to api_keys.json for backward compatibility
    if not keys and CONFIG_FILE.exists():
        try:
            keys = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"❌ Failed to load api_keys.json: {e}")
            keys = {}
    
    return keys


def get_gemini_key() -> str | None:
    return load_api_keys().get("gemini_api_key")


def get_openrouter_key() -> str | None:
    return load_api_keys().get("openrouter_api_key")


def is_configured() -> bool:
    key = get_gemini_key()
    return bool(key and len(key) > 15)