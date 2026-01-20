"""Direct test of LiteLLM endpoint with proper authentication."""

import requests
import json

url = "http://app.ai-grid.io:4000/v1/chat/completions"
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer sk-mhOCLLmm0o8AcVr-kkVp9g"
}
data = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {"role": "user", "content": "Say hello"}
    ],
    "max_tokens": 50
}

print("Testing LiteLLM endpoint...")
print(f"URL: {url}")
print(f"Model: {data['model']}")
print(f"API Key: sk-mhOCL...Vp9g")
print()

try:
    response = requests.post(url, headers=headers, json=data, timeout=30)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("\n✅ SUCCESS! API key is working!")
    else:
        print(f"\n❌ Error: {response.status_code}")
        
except Exception as e:
    print(f"❌ Exception: {e}")
