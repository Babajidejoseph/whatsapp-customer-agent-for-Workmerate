"""Test the full agent flow with custom LLM."""

import asyncio
from app.agent.core import get_agent

async def test_agent():
    """Test the agent with a sample message."""
    
    agent = get_agent()
    
    test_phone = "whatsapp:+2349164927191"
    test_message = "What services do you offer?"
    
    print(f"Testing agent with message: '{test_message}'")
    print(f"From: {test_phone}")
    print()
    
    try:
        response = await agent.process_message(test_phone, test_message)
        print(f"✅ Agent Response:")
        print(response)
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_agent())
