"""Test script to debug custom LLM API connection."""

import asyncio
from openai import AsyncOpenAI

async def test_custom_llm():
    """Test the custom LLM endpoint."""
    
    # Your custom LLM configuration
    api_key = "sk-mhOCLLmm0o8AcVr-kkVp9g"
    base_url = "http://app.ai-grid.io:4000/v1"
    model = "openai/gpt-oss-20b"
    
    print(f"Testing custom LLM:")
    print(f"  Base URL: {base_url}")
    print(f"  Model: {model}")
    print(f"  API Key: {api_key[:10]}...")
    print()
    
    client = AsyncOpenAI(
        api_key=api_key,
        base_url=base_url
    )
    
    try:
        print("Sending test message to LLM...")
        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say hello in one sentence."}
            ],
            max_tokens=50,
            temperature=0.7
        )
        
        print("✅ Success!")
        print(f"Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print(f"Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_custom_llm())
