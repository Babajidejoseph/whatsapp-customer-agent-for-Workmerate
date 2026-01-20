"""Debug script to test exact agent flow."""

import asyncio
import logging
from openai import AsyncOpenAI
from app.config import get_settings

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def test_exact_flow():
    """Test the exact flow the agent uses."""
    
    settings = get_settings()
    client = AsyncOpenAI(
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url
    )
    model = "openai/gpt-oss-20b"
    
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What services do you offer?"}
    ]
    
    print("Sending request to LLM...")
    response = await client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=500,
        temperature=0.7
    )
    
    print("\n=== Extraction Test ===")
    assistant_message = response.choices[0].message.content
    print(f"1. Standard content: {assistant_message}")
    
    if assistant_message is None:
        print("2. Content is None, trying reasoning_content...")
        message_dict = response.choices[0].message.model_dump() if hasattr(response.choices[0].message, 'model_dump') else {}
        print(f"3. Message dict keys: {list(message_dict.keys())}")
        print(f"4. Full message dict: {message_dict}")
        
        if 'reasoning_content' in message_dict:
            print(f"5. ✅ reasoning_content found: {message_dict['reasoning_content']}")
            assistant_message = message_dict['reasoning_content']
        else:
            print("5. ❌ No reasoning_content in dict")
    
    print(f"\n=== Final Message ===")
    print(assistant_message)

if __name__ == "__main__":
    asyncio.run(test_exact_flow())
