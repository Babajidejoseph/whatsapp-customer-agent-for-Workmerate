"""Utility functions for webhook operations"""

import logging

logger = logging.getLogger(__name__)


def _detect_handoff_request(message: str) -> bool:
    """
    Detect if user is requesting to speak with a human
    
    Args:
        message: User's message text
        
    Returns:
        True if handoff requested
    """
    message_lower = message.lower()
    
    # Keywords that indicate user wants human help
    handoff_keywords = [
        "speak to human",
        "talk to person",
        "customer service",
        "speak to agent",
        "talk to agent",
        "human agent",
        "real person",
        "escalate",
        "supervisor",
        "manager",
        "representative",
        "support agent"
    ]
    
    return any(keyword in message_lower for keyword in handoff_keywords)
