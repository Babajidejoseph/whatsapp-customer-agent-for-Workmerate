"""Test if settings are loaded correctly."""

from app.config import get_settings

settings = get_settings()

print("=== Current Settings ===")
print(f"OPENAI_API_KEY: {settings.openai_api_key}")
print(f"OPENAI_BASE_URL: {settings.openai_base_url}")
print(f"TWILIO_ACCOUNT_SID: {settings.twilio_account_sid}")
print(f"TWILIO_WHATSAPP_NUMBER: {settings.twilio_whatsapp_number}")
print()

# Check if they match .env
print("=== Verification ===")
expected_key = "sk-mhOCLLmm0o8AcVr-kkVp9g"
expected_url = "http://app.ai-grid.io:4000/v1"

if settings.openai_api_key == expected_key:
    print("✅ API key matches .env")
else:
    print(f"❌ API key mismatch!")
    print(f"   Expected: {expected_key}")
    print(f"   Got: {settings.openai_api_key}")

if settings.openai_base_url == expected_url:
    print("✅ Base URL matches .env")
else:
    print(f"❌ Base URL mismatch!")
    print(f"   Expected: {expected_url}")
    print(f"   Got: {settings.openai_base_url}")
