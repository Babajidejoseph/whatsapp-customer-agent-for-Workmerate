"""
Debug script to send the pricing PDF via Twilio.
This helps verify that the BASE_URL is correct and Twilio can access the media.
"""

import asyncio
import logging
from app.config import get_settings
from app.twilio.client import get_twilio_client

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("debug_media")

async def test_media_send():
    settings = get_settings()
    
    print("\n" + "="*50)
    print("DEBUG: MEDIA SENDING")
    print("="*50)
    print(f"Current BASE_URL: {settings.base_url}")
    
    # Construct media URL as the agent does
    media_path = "static/Workmerate_ERP_Pricing.pdf"
    base = settings.base_url.rstrip('/')
    path = media_path.lstrip('/')
    media_url = f"{base}/{path}"
    
    print(f"Constructed Media URL: {media_url}")
    
    # Recipient
    to_number = "whatsapp:+2349164927191" # Hardcoded for test/debug
    
    print(f"\nAttempting to send to: {to_number}...")
    
    client = get_twilio_client()
    
    try:
        response = await client.send_whatsapp_message(
            to=to_number,
            message="Debug: Here is the pricing PDF you requested.",
            media_url=media_url
        )
        print(f"✅ Twilio API Request Successful!")
        print(f"SID: {response.sid}")
        print(f"Status: {response.status}")
        print("\nNOTE: Even if Successful here, if the URL is unreachable,")
        print("WhatsApp will fail to deliver the media silently or with a generic error on the client.")
        print("Check your phone!")
        
    except Exception as e:
        print(f"❌ Error Sending Message: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_media_send())
