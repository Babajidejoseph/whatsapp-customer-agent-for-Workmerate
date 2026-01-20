"""Direct test to bypass background tasks and call agent directly."""

import asyncio
from app.agent.core import get_agent
from app.twilio.client import get_twilio_client

async def test_direct_webhook_flow():
    """Test the exact flow that happens in the webhook."""
    
    sender = "whatsapp:+2349164927191"
    message_text = "Hello, what services do you offer?"
    
    print(f"🔵 Starting direct test for {sender}")
    print(f"🔵 Message: '{message_text}'")
    
    try:
        # Get the agent
        print(f"🔵 Getting agent instance...")
        agent = get_agent()
        print(f"🔵 Agent instance obtained: {type(agent)}")
        
        # Process the message
        print(f"🔵 Calling agent.process_message...")
        response_text = await agent.process_message(sender, message_text)
        print(f"🔵 Agent response received: '{response_text[:100]}...'")
        
        # Send response via Twilio
        print(f"🔵 Sending response via Twilio...")
        twilio_client = get_twilio_client()
        await twilio_client.send_whatsapp_message(
            to=sender,
            message=response_text
        )
        
        print(f"✅ Successfully sent response to {sender}")
        print(f"✅ Full response: {response_text}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_direct_webhook_flow())
