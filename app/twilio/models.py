"""Pydantic models for Twilio API payloads."""

from typing import Optional
from pydantic import BaseModel, Field


class TwilioMessageResponse(BaseModel):
    """Response from sending a message via Twilio."""
    
    sid: str = Field(..., description="Twilio message SID")
    status: str = Field(..., description="Message status")
    error_code: Optional[int] = Field(None, description="Error code if failed")
    error_message: Optional[str] = Field(None, description="Error message if failed")
