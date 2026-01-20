"""Simple test to verify API is accessible and returning data"""

import asyncio
from openai import AsyncOpenAI
import httpx

async def test_api():
    # Test 1: Direct httpx call
    print("Testing API with httpx...")
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                "http://app.ai-grid.io:4000/v1/chat/completions",
                headers={
                    "Authorization": "Bearer sk-mhOCLLmm0o8AcVr-kkVp9g",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "openai/gpt-oss-20b",
                    "messages": [{"role": "user", "content": "Say hello"}],
                    "max_tokens": 20
                }
            )
            print(f"HTTP Status: {response.status_code}")
            print(f"Response: {response.text[:500]}")
            
            if response.status_code == 200:
                print("✅ Direct HTTP works!")
            else:
                print(f"❌ HTTP failed: {response.text}")
        except Exception as e:
            print(f"❌ HTTP Error: {e}")
    
    # Test 2: OpenAI SDK
    print("\nTesting API with OpenAI SDK...")
    try:
        client = AsyncOpenAI(
            api_key="sk-mhOCLLmm0o8AcVr-kkVp9g",
            base_url="http://app.ai-grid.io:4000/v1",
            timeout=60.0
        )
        
        response = await client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": "Say hello"}],
            max_tokens=20
        )
        
        print(f"✅ OpenAI SDK works!")
        print(f"Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"❌ OpenAI SDK Error: {e}")

asyncio.run(test_api())
