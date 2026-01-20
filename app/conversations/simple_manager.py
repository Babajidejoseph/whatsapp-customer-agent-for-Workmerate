"""Simplified conversation manager - state tracking only, no Twilio API calls"""

import logging
from typing import Optional
from datetime import datetime
import uuid

from app.conversations.state import get_conversation_state
from app.config import get_settings

logger = logging.getLogger(__name__)


class SimpleConversationManager:
    """Simplified conversation manager - just state tracking, no Twilio API"""
    
    def __init__(self):
        self.state = get_conversation_state()
        self.settings = get_settings()
    
    def get_or_create_customer_conversation(
        self,
        customer_phone: str
    ) -> tuple[str, bool]:
        """
        Get existing conversation for customer or create new one
        Just tracks state, doesn't create actual Twilio Conversations
        
        Returns:
            tuple: (conversation_id, is_new)
        """
        # Check if customer has existing conversation
        existing_state = self.state.get_by_customer(customer_phone)
        
        if existing_state and existing_state.get('conversation_id'):
            conv_id = existing_state['conversation_id']
            logger.info(f"📋 Using existing conversation for {customer_phone}: {conv_id}")
            return conv_id, False
        
        # Create new "pseudo-conversation" (just an ID for tracking)
        conv_id = f"CONV_{uuid.uuid4().hex[:12]}"
        
        # Initialize state with message history
        self.state.set(conv_id, {
            'conversation_id': conv_id,
            'customer_phone': customer_phone,
            'bot_active': True,
            'human_agent': None,  # Email/ID of human agent
            'created_at': datetime.utcnow().isoformat(),
            'last_message_from': 'user',
            'last_message_at': datetime.utcnow().isoformat(),
            'messages': []  # Store message history
        })
        
        logger.info(f"✅ Created new conversation for {customer_phone}: {conv_id}")
        return conv_id, True
    
    def add_message(
        self,
        conversation_id: str,
        sender: str,  # 'user', 'bot', or 'human'
        message: str
    ):
        """Add message to conversation history"""
        state = self.state.get(conversation_id)
        if not state:
            return
        
        messages = state.get('messages', [])
        messages.append({
            'sender': sender,
            'message': message,
            'timestamp': datetime.utcnow().isoformat()
        })
        
        # Keep only last 50 messages
        if len(messages) > 50:
            messages = messages[-50:]
        
        self.state.update(conversation_id, {'messages': messages})
    
    def add_human_agent(
        self,
        conversation_id: str,
        agent_identity: str
    ) -> str:
        """
        Human agent takes over conversation
        
        Args:
            conversation_id: Conversation ID
            agent_identity: Agent's identity (email or ID)
            
        Returns:
            Success message
        """
        state = self.state.get(conversation_id)
        if not state:
            raise ValueError(f"Conversation {conversation_id} not found")
        
        # Update state: pause bot, set human agent
        self.state.update(conversation_id, {
            'bot_active': False,
            'human_agent': agent_identity,
            'takeover_at': datetime.utcnow().isoformat()
        })
        
        logger.info(f"👤 Human agent {agent_identity} took over conversation {conversation_id}")
        return f"takeover_{conversation_id}"
    
    def remove_human_agent(self, conversation_id: str):
        """
        Release conversation back to bot
        
        Args:
            conversation_id: Conversation ID
        """
        state = self.state.get(conversation_id)
        if not state:
            raise ValueError(f"Conversation {conversation_id} not found")
        
        if not state.get('human_agent'):
            logger.warning(f"⚠️  No human agent in conversation {conversation_id}")
            return
        
        # Update state: resume bot, clear human agent
        self.state.update(conversation_id, {
            'bot_active': True,
            'human_agent': None,
            'released_at': datetime.utcnow().isoformat()
        })
        
        logger.info(f"🤖 Bot resumed for conversation {conversation_id}")
    
    def should_bot_respond(self, conversation_id: str) -> bool:
        """Check if bot should respond to this conversation"""
        state = self.state.get(conversation_id)
        return state.get('bot_active', True) if state else True
    
    def update_last_message(self, conversation_id: str, from_who: str):
        """Update last message metadata"""
        self.state.update(conversation_id, {
            'last_message_from': from_who,
            'last_message_at': datetime.utcnow().isoformat()
        })


# Singleton
_manager: Optional[SimpleConversationManager] = None


def get_simple_conversation_manager() -> SimpleConversationManager:
    """Get or create simple conversation manager singleton"""
    global _manager
    if _manager is None:
        _manager = SimpleConversationManager()
    return _manager
