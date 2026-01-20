"""Direct API test for custom LLM endpoint"""

import asyncio
import httpx
from openai import AsyncOpenAI

async def test_direct_api():
    """Test the custom LLM API directly"""
    
    print("=" * 60)
    print("Testing Custom LLM API Endpoint")
    print("=" * 60)
    
    api_key = "sk-mhOCLLmm0o8AcVr-kkVp9g"
    base_url = "http://app.ai-grid.io:4000/v1"
    
    # Test 1: Direct HTTP request
    print("\n[Test 1] Direct HTTP POST request...")
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(
                f"{base_url}/chat/completions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "openai/gpt-oss-20b",
                    "messages": [
                        {"role": "user", "content": "Say hello"}
                    ],
                    "max_tokens": 50
                }
            )
            print(f"  Status: {response.status_code}")
            print(f"  Response: {response.text[:500]}")
        except Exception as e:
            print(f"  ❌ Error: {e}")
    
    # Test 2: Using OpenAI SDK
    print("\n[Test 2] Using OpenAI AsyncClient...")
    try:
        client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url
        )
        
        response = await client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": "Say hello"}
            ],
            max_tokens=50,
            timeout=30.0
        )
        
        print(f"  ✅ Success!")
        print(f"  Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        print(f"  Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
    
    # Test 3: Alternative model names
    print("\n[Test 3] Testing alternative model names...")
    model_names = [
        "openai/gpt-oss-20b",
        "gpt-oss-20b",
        "openai/gpt-4o-mini",
        "gpt-4o-mini"
    ]
    
    for model in model_names:
        print(f"\n  Testing model: {model}")
        async with httpx.AsyncClient(timeout=30.0) as client:
            try:
                response = await client.post(
                    f"{base_url}/chat/completions",
                    headers={
                        "Authorization": f"Bearer {api_key}",
                        "Content-Type": "application/json"
                    },
                    json={
                        "model": model,
                        "messages": [{"role": "user", "content": "test"}],
                        "max_tokens": 10
                    }
                )
                if response.status_code == 200:
                    print(f"    ✅ {model} works!")
                    data = response.json()
                    if 'choices' in data:
                        print(f"    Response: {data['choices'][0]}")
                else:
                    print(f"    ❌ {model} failed: {response.status_code}")
                    print(f"    Error: {response.text[:200]}")
            except Exception as e:
                print(f"    ❌ {model} error: {e}")

if __name__ == "__main__":
    asyncio.run(test_direct_api())
