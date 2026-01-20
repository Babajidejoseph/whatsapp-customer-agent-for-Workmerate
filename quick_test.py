"""Quick test of the fixed agent"""

import asyncio
from app.agent.core import get_agent

async def test():
    agent = get_agent()
    print(f"✅ Agent initialized with model: {agent.model}")
    
    print("\n📤 Testing message processing...")
    try:
        response = await agent.process_message(
           "whatsapp:+2348012345678",
            "Hi, can you tell me about your ERP implementation services?"
        )
        print(f"✅ SUCCESS! Response received ({len(response)} chars)")
        print(f"\n📝 Response preview:\n{response[:300]}...\n")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test())
    print("\n" + "="*60)
    if success:
        print("✅ AGENT IS WORKING!")
    else:
        print("❌ AGENT STILL HAS ISSUES")
    print("="*60)
