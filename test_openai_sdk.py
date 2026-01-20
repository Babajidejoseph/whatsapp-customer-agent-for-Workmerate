"""Test OpenAI SDK with explicit configuration for LiteLLM."""

import asyncio
from openai import AsyncOpenAI

async def test_openai_sdk():
    """Test OpenAI SDK with LiteLLM proxy."""
    
    # Try with explicit configuration
    client = AsyncOpenAI(
        api_key="sk-mhOCLLmm0o8AcVr-kkVp9g",
        base_url="http://app.ai-grid.io:4000/v1",
        timeout=30.0,
        max_retries=0  # Disable retries to see exact error
    )
    
    print("Testing OpenAI SDK with LiteLLM...")
    print(f"Base URL: {client.base_url}")
    print(f"API Key: sk-mhOCL...Vp9g")
    print()
    
    try:
        response = await client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": "Say hello"}
            ],
            max_tokens=50
        )
        
        print("✅ SUCCESS!")
        print(f"Response: {response.choices[0].message.content}")
        print(f"Reasoning: {response.choices[0].message.model_dump().get('reasoning_content', 'N/A')}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_openai_sdk())
