"""Pydantic models for Termii API payloads."""

from typing import Optional
from pydantic import BaseModel, Field


class InboundMessage(BaseModel):
    """Webhook payload for incoming WhatsApp messages from Termii."""
    
    type: str = Field(..., description="Message type, e.g., 'inbound'")
    id: Optional[str] = Field(None, description="Request ID")
    message_id: Optional[str] = Field(None, description="Message ID")
    receiver: Optional[str] = Field(None, description="Destination phone number")
    sender: str = Field(..., description="Sender phone number")
    message: str = Field(..., description="Message content")
    received_at: Optional[str] = Field(None, description="Timestamp of message")
    cost: Optional[float] = Field(None, description="Message cost")
    status: Optional[str] = Field(None, description="Message status")
    channel: Optional[str] = Field(None, description="Channel: whatsapp, sms, etc.")


class OutboundMessage(BaseModel):
    """Request payload for sending WhatsApp messages via Termii."""
    
    to: str = Field(..., description="Recipient phone number")
    from_: str = Field(..., alias="from", description="Sender ID")
    sms: str = Field(..., description="Message content")
    type: str = Field(default="plain", description="Message type")
    channel: str = Field(default="whatsapp", description="Channel to use")
    api_key: str = Field(..., description="Termii API key")


class MessageResponse(BaseModel):
    """Response from Termii messaging API."""
    
    code: Optional[str] = Field(None, description="Response code")
    balance: Optional[float] = Field(None, description="Account balance")
    message_id: Optional[str] = Field(None, description="Message ID")
    message: Optional[str] = Field(None, description="Status message")
    user: Optional[str] = Field(None, description="User name")
