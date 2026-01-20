"""Check the exact response structure from the API"""

import asyncio
from openai import AsyncOpenAI
import json

async def check_response_structure():
    client = AsyncOpenAI(
        api_key="sk-mhOCLLmm0o8AcVr-kkVp9g",
        base_url="http://app.ai-grid.io:4000/v1",
        timeout=60.0
    )
    
    response = await client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": "Say hello"}],
        max_tokens=50
    )
    
    print("Full Response Object:")
    print(f"Type: {type(response)}")
    print(f"\nResponse attributes:")
    print(dir(response))
    
    print(f"\n\nChoices:")
    print(f"Number of choices: {len(response.choices)}")
    
    print(f"\nFirst choice:")
    choice = response.choices[0]
    print(f"Choice type: {type(choice)}")
    print(f"Choice attributes: {dir(choice)}")
    
    print(f"\nMessage:")
    message = choice.message
    print(f"Message type: {type(message)}")
    print(f"Message attributes: {dir(message)}")
    
    print(f"\n\nMessage content field: {message.content}")
    
    # Try to get as dict
    if hasattr(message, 'model_dump'):
        print(f"\nMessage as dict:")
        msg_dict = message.model_dump()
        print(json.dumps(msg_dict, indent=2))
    
    # Check all fields
    print(f"\n\nChecking all message fields:")
    for attr in dir(message):
        if not attr.startswith('_'):
            try:
                value = getattr(message, attr)
                if not callable(value) and value is not None:
                    print(f"  {attr}: {value}")
            except:
                pass

asyncio.run(check_response_structure())
