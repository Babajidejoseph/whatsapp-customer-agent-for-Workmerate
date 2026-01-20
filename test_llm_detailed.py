"""Test script to debug custom LLM API response format."""

import asyncio
import json
from openai import AsyncOpenAI

async def test_custom_llm_detailed():
    """Test the custom LLM endpoint and show full response."""
    
    # Your custom LLM configuration
    api_key = "sk-mhOCLLmm0o8AcVr-kkVp9g"
    base_url = "http://app.ai-grid.io:4000/v1"
    model = "openai/gpt-oss-20b"
    
    print(f"Testing custom LLM with detailed output:")
    print(f"  Base URL: {base_url}")
    print(f"  Model: {model}")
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
        
        print("\n✅ API call succeeded!")
        print("\n=== FULL RESPONSE ===")
        print(f"Type: {type(response)}")
        print(f"Response object: {response}")
        print("\n=== RESPONSE DICT ===")
        print(json.dumps(response.model_dump(), indent=2))
        
        print("\n=== ACCESSING CONTENT ===")
        if response.choices and len(response.choices) > 0:
            choice = response.choices[0]
            print(f"Choice: {choice}")
            print(f"Message: {choice.message}")
            print(f"Content: {choice.message.content}")
            
            if choice.message.content:
                print(f"\n✅ Got content: {choice.message.content}")
            else:
                print(f"\n⚠️  Content is None or empty")
        else:
            print("❌ No choices in response")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_custom_llm_detailed())
