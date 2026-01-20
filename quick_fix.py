"""Quick fix script for WhatsApp Agent LLM issue"""

import os
import shutil
from pathlib import Path

print("=" * 60)
print("WhatsApp Agent - Quick Fix Script")
print("=" * 60)

# Get the project root
project_root = Path(__file__).parent

print("\n[1/3] Clearing Python cache...")
cache_dirs = [
    project_root / "app" / "__pycache__",
    project_root / "app" / "agent" / "__pycache__",
    project_root / "app" / "api" / "__pycache__",
    project_root / "app" / "twilio" / "__pycache__",
    project_root / "__pycache__",
]

for cache_dir in cache_dirs:
    if cache_dir.exists():
        try:
            shutil.rmtree(cache_dir)
            print(f"  ✅ Cleared: {cache_dir.name}")
        except Exception as e:
            print(f"  ⚠️  Could not clear {cache_dir.name}: {e}")

print("\n[2/3] Verifying .env file...")
env_file = project_root / ".env"
if env_file.exists():
    print(f"  ✅ .env file exists")
    with open(env_file, 'r') as f:
        lines = f.readlines()
        for line in lines:
            if line.startswith("OPENAI_API_KEY"):
                key_preview = line.split("=")[1].strip()[:15]
                print(f"  ✅ API Key configured: {key_preview}...")
            if line.startswith("OPENAI_BASE_URL"):
                url = line.split("=")[1].strip()
                print(f"  ✅ Base URL: {url}")
else:
    print(f"  ❌ .env file not found!")

print("\n[3/3] Recommendations:")
print("  1. Restart your uvicorn server:")
print("     - Press Ctrl+C in the uvicorn terminal")
print("     - Run: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload")
print()
print("  2. Alternative: Switch to OpenAI")
print("     - Update .env OPENAI_BASE_URL to: https://api.openai.com/v1")
print("     - Update .env OPENAI_API_KEY to your OpenAI key")
print("     - Update app/agent/core.py line 58:")
print("       self.model = 'gpt-4o-mini'")
print()
print("  3. Test again:")
print("     - Run: python comprehensive_test.py")
print("     - Or send a WhatsApp message to your Twilio number")

print("\n" + "=" * 60)
print("Fix script complete!")
print("=" * 60)
