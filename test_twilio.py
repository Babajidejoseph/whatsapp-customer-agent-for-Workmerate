"""Test script to verify Twilio integration."""

import asyncio
import logging
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

from app.config import get_settings
from app.twilio.client import get_twilio_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def test_twilio_config():
    """Verify Twilio settings are loaded and client can be initialized."""
    try:
        settings = get_settings()
        print("--- Twilio Configuration ---")
        print(f"Account SID: {settings.twilio_account_sid[:5]}...")
        print(f"Auth Token: {'*' * 8}")
        print(f"WhatsApp Number: {settings.twilio_whatsapp_number}")
        print("----------------------------")
        
        client = get_twilio_client()
        print("Twilio client initialized successfully.")
        
        # Uncomment the following lines to send a real test message
        # target_number = "whatsapp:+234..." # Replace with your number
        # print(f"Sending test message to {target_number}...")
        # response = await client.send_whatsapp_message(
        #     to=target_number,
        #     message="Hello from your WhatsApp Customer Agent! Twilio integration is working."
        # )
        # print(f"Message SID: {response.sid}")
        # print(f"Status: {response.status}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(test_twilio_config())
