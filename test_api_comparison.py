"""Test the API with direct HTTP call vs OpenAI SDK"""

import asyncio
import httpx
from openai import AsyncOpenAI

API_KEY = "sk-mhOCLLmm0o8AcVr-kkVp9g"
BASE_URL = "http://app.ai-grid.io:4000/v1"

async def test_direct_http():
    """Test with raw HTTP request"""
    print("=" * 60)
    print("Test 1: Direct HTTP Request")
    print("=" * 60)
    
    async with httpx.AsyncClient(timeout=60.0) as client:
        try:
            response = await client.post(
                f"{BASE_URL}/chat/completions",
                headers={
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "openai/gpt-oss-20b",
                    "messages": [
                        {"role": "user", "content": "Say hello in one sentence"}
                    ],
                    "max_tokens": 50,
                    "temperature": 0.7
                }
            )
            
            print(f"Status Code: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                print(f"✅ SUCCESS!")
                print(f"Response: {data}")
                if 'choices' in data:
                    print(f"\nMessage: {data['choices'][0]}")
                return True
            else:
                print(f"❌ FAILED")
                print(f"Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error: {e}")
            import traceback
            traceback.print_exc()
            return False

async def test_openai_sdk():
    """Test with OpenAI SDK"""
    print("\n" + "=" * 60)
    print("Test 2: OpenAI SDK")
    print("=" * 60)
    
    try:
        client = AsyncOpenAI(
            api_key=API_KEY,
            base_url=BASE_URL,
            timeout=60.0
        )
        
        response = await client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": "Say hello in one sentence"}
            ],
            max_tokens=50,
            temperature=0.7
        )
        
        print(f"✅ SUCCESS!")
        print(f"Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        return False

async def main():
    result1 = await test_direct_http()
    result2 = await test_openai_sdk()
    
    print("\n" + "=" * 60)
    print("RESULTS:")
    print(f"Direct HTTP: {'✅ WORKS' if result1 else '❌ FAILS'}")
    print(f"OpenAI SDK: {'✅ WORKS' if result2 else '❌ FAILS'}")
    print("=" * 60)
    
    if result1 and not result2:
        print("\n💡 The API works with HTTP but not the OpenAI SDK.")
        print("   This suggests a format/header difference.")
    elif not result1 and not result2:
        print("\n⚠️  Both methods fail - check your API key/endpoint")
    elif result1 and result2:
        print("\n🎉 Both methods work! The agent should be working.")

if __name__ == "__main__":
    asyncio.run(main())
