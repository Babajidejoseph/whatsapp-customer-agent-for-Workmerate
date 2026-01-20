"""Async Termii API client for WhatsApp messaging."""

import logging
from typing import Optional

import httpx

from app.config import get_settings
from app.termii.models import MessageResponse

logger = logging.getLogger(__name__)


class TermiiClient:
    """Client for interacting with Termii WhatsApp API."""
    
    def __init__(self):
        """Initialize the Termii client with settings."""
        self.settings = get_settings()
        self.base_url = self.settings.termii_base_url
        self.api_key = self.settings.termii_api_key
        self.sender_id = self.settings.termii_sender_id
    
    async def send_whatsapp_message(
        self,
        to: str,
        message: str,
        media_url: Optional[str] = None,
        media_caption: Optional[str] = None
    ) -> MessageResponse:
        """
        Send a WhatsApp message to a recipient.
        
        Args:
            to: Recipient phone number (with country code, e.g., 2347012345678)
            message: Text message content
            media_url: Optional URL to media file
            media_caption: Optional caption for media
            
        Returns:
            MessageResponse with delivery status
        """
        endpoint = f"{self.base_url}/api/sms/send"
        
        payload = {
            "to": to,
            "from": self.sender_id,
            "sms": message,
            "type": "plain",
            "channel": "whatsapp",
            "api_key": self.api_key,
        }
        
        # Add media if provided
        if media_url:
            payload["media"] = {
                "url": media_url,
                "caption": media_caption or ""
            }
        
        logger.info(f"Sending WhatsApp message to {to}")
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    endpoint,
                    json=payload,
                    headers={"Content-Type": "application/json"},
                    timeout=30.0
                )
                response.raise_for_status()
                data = response.json()
                logger.info(f"Message sent successfully: {data.get('message_id')}")
                return MessageResponse(**data)
                
            except httpx.HTTPStatusError as e:
                logger.error(f"HTTP error sending message: {e.response.status_code}")
                raise
            except httpx.RequestError as e:
                logger.error(f"Request error sending message: {e}")
                raise


# Create a singleton instance
_client: Optional[TermiiClient] = None


def get_termii_client() -> TermiiClient:
    """Get or create the Termii client singleton."""
    global _client
    if _client is None:
        _client = TermiiClient()
    return _client
