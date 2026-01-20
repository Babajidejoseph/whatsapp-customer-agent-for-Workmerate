"""Test the API with the new model name"""
import asyncio
from openai import AsyncOpenAI

async def test_new_model():
    print("Testing openai/Qwen2-7B-instruct model...")
    
    client = AsyncOpenAI(
        api_key="sk-mhOCLLmm0o8AcVr-kkVp9g",
        base_url="http://app.ai-grid.io:4000/v1",
        timeout=60.0  # Increase timeout
    )
    
    try:
        response = await client.chat.completions.create(
            model="openai/Qwen2-7B-instruct",
            messages=[{"role": "user", "content": "Say hello"}],
            max_tokens=50
        )
        
        print("✅ SUCCESS!")
        print(f"Response: {response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_new_model())
    if not success:
        print("\n⚠️  The API is not responding - this might be a timeout or server issue")
