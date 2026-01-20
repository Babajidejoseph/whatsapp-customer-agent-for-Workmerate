"""Twilio API client for WhatsApp messaging."""

import logging
from typing import Optional
from twilio.rest import Client
import asyncio

from app.config import get_settings
from app.twilio.models import TwilioMessageResponse

logger = logging.getLogger(__name__)


class TwilioClient:
    """Client for interacting with Twilio WhatsApp API."""
    
    def __init__(self):
        """Initialize the Twilio client with settings."""
        self.settings = get_settings()
        self.client = Client(
            self.settings.twilio_account_sid,
            self.settings.twilio_auth_token
        )
        self.from_whatsapp_number = self.settings.twilio_whatsapp_number
    
    async def send_whatsapp_message(
        self,
        to: str,
        message: str,
        media_url: Optional[str] = None
    ) -> TwilioMessageResponse:
        """
        Send a WhatsApp message via Twilio.
        
        Args:
            to: Recipient phone number (with whatsapp: prefix and country code)
            message: Text message content
            media_url: Optional URL to media file
            
        Returns:
            TwilioMessageResponse with delivery status
        """
        # Ensure recipient has whatsapp: prefix
        if not to.startswith('whatsapp:'):
            to = f'whatsapp:{to}'
            
        logger.info(f"Sending WhatsApp message to {to}")
        
        try:
            # Twilio's Python library is synchronous, we run it in a thread pool
            loop = asyncio.get_event_loop()
            
            def _send():
                params = {
                    "from_": self.from_whatsapp_number,
                    "to": to,
                    "body": message
                }
                if media_url:
                    params["media_url"] = [media_url]
                
                return self.client.messages.create(**params)

            msg = await loop.run_in_executor(None, _send)
            
            logger.info(f"Message sent successfully: {msg.sid}")
            return TwilioMessageResponse(
                sid=msg.sid,
                status=msg.status,
                error_code=msg.error_code,
                error_message=msg.error_message
            )
                
        except Exception as e:
            logger.error(f"Error sending Twilio message: {e}")
            raise


# Create a singleton instance
_client: Optional[TwilioClient] = None


def get_twilio_client() -> TwilioClient:
    """Get or create the Twilio client singleton."""
    global _client
    if _client is None:
        _client = TwilioClient()
    return _client
