"""Quick test script to debug Twilio message sending."""

import asyncio
from app.config import get_settings
from app.twilio.client import get_twilio_client

async def test_send():
    """Test sending a message via Twilio."""
    settings = get_settings()
    print(f"Account SID: {settings.twilio_account_sid[:10]}...")
    print(f"From Number: {settings.twilio_whatsapp_number}")
    
    client = get_twilio_client()
    
    try:
        response = await client.send_whatsapp_message(
            to="whatsapp:+2349164927191",
            message="Test message from the agent!"
        )
        print(f"✅ Message sent successfully!")
        print(f"SID: {response.sid}")
        print(f"Status: {response.status}")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_send())
