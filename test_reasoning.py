"""Test script to extract reasoning_content from custom LLM."""

import asyncio
import json
from openai import AsyncOpenAI

async def test_reasoning_content():
    """Test extracting reasoning_content from custom LLM."""
    
    api_key = "sk-mhOCLLmm0o8AcVr-kkVp9g"
    base_url = "http://app.ai-grid.io:4000/v1"
    model = "openai/gpt-oss-20b"
    
    client = AsyncOpenAI(api_key=api_key, base_url=base_url)
    
    try:
        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "What is 2+2? Answer in one sentence."}
            ],
            max_tokens=100,
            temperature=0.7
        )
        
        print("=== Response Structure ===")
        response_dict = response.model_dump()
        print(json.dumps(response_dict, indent=2))
        
        print("\n=== Extracting Content ===")
        choice = response.choices[0]
        message = choice.message
        
        # Try standard content
        print(f"Standard content: {message.content}")
        
        # Try to access reasoning_content from the dict
        message_dict = message.model_dump() if hasattr(message, 'model_dump') else {}
        print(f"\nMessage dict keys: {message_dict.keys()}")
        
        if 'reasoning_content' in message_dict:
            print(f"✅ Found reasoning_content: {message_dict['reasoning_content']}")
        else:
            print("❌ No reasoning_content field")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_reasoning_content())
