"""Conversation manager - high-level conversation operations"""

import logging
from typing import Optional
from datetime import datetime

from app.conversations.client import get_conversations_client
from app.conversations.state import get_conversation_state
from app.config import get_settings

logger = logging.getLogger(__name__)


class ConversationManager:
    """Manage conversations for customers"""
    
    def __init__(self):
        self.client = get_conversations_client()
        self.state = get_conversation_state()
        self.settings = get_settings()
    
    def get_or_create_customer_conversation(
        self,
        customer_phone: str
    ) -> tuple[str, bool]:
        """
        Get existing conversation for customer or create new one
        
        Returns:
            tuple: (conversation_sid, is_new)
        """
        # Check if customer has existing conversation
        existing_state = self.state.get_by_customer(customer_phone)
        
        if existing_state and existing_state.get('conversation_sid'):
            conv_sid = existing_state['conversation_sid']
            logger.info(f"📋 Using existing conversation for {customer_phone}: {conv_sid}")
            return conv_sid, False
        
        # Create new conversation
        unique_name = f"whatsapp_{customer_phone.replace('+', '').replace(':', '_')}"
        friendly_name = f"WhatsApp: {customer_phone}"
        
        try:
            conversation = self.client.create_conversation(
                friendly_name=friendly_name,
                unique_name=unique_name
            )
            
            # Add customer as participant
            self.client.add_participant(
                conversation_sid=conversation.sid,
                messaging_binding_address=customer_phone,
                messaging_binding_proxy_address=self.settings.twilio_whatsapp_number
            )
            
            # Initialize state
            self.state.set(conversation.sid, {
                'conversation_sid': conversation.sid,
                'customer_phone': customer_phone,
                'bot_active': True,
                'human_participant': None,
                'created_at': datetime.utcnow().isoformat(),
                'last_message_from': 'user'
            })
            
            logger.info(f"✅ Created new conversation for {customer_phone}: {conversation.sid}")
            return conversation.sid, True
            
        except Exception as e:
            logger.error(f"❌ Failed to create conversation: {e}")
            raise
    
    def add_human_agent(
        self,
        conversation_sid: str,
        agent_identity: str
    ) -> str:
        """
        Add human agent to conversation and pause bot
        
        Args:
            conversation_sid: Conversation SID
            agent_identity: Agent's identity (email or ID)
            
        Returns:
            Participant SID
        """
        try:
            # Add human as participant
            participant = self.client.add_participant(
                conversation_sid=conversation_sid,
                identity=agent_identity
            )
            
            # Update state: pause bot, set human participant
            self.state.set_human_participant(conversation_sid, participant.sid)
            
            logger.info(f"👤 Human agent {agent_identity} joined conversation {conversation_sid}")
            return participant.sid
            
        except Exception as e:
            logger.error(f"❌ Failed to add human agent: {e}")
            raise
    
    def remove_human_agent(self, conversation_sid: str):
        """
        Remove human agent and resume bot
        
        Args:
            conversation_sid: Conversation SID
        """
        try:
            state = self.state.get(conversation_sid)
            if not state or not state.get('human_participant'):
                logger.warning(f"⚠️  No human participant in conversation {conversation_sid}")
                return
            
            # Remove human participant
            self.client.remove_participant(
                conversation_sid=conversation_sid,
                participant_sid=state['human_participant']
            )
            
            # Update state: resume bot, clear human participant
            self.state.set_human_participant(conversation_sid, None)
            
            logger.info(f"🤖 Bot resumed for conversation {conversation_sid}")
            
        except Exception as e:
            logger.error(f"❌ Failed to remove human agent: {e}")
            raise
    
    def should_bot_respond(self, conversation_sid: str) -> bool:
        """Check if bot should respond to this conversation"""
        return self.state.is_bot_active(conversation_sid)
    
    def send_bot_message(self, conversation_sid: str, message: str):
        """Send message as bot"""
        try:
            self.client.send_message(
                conversation_sid=conversation_sid,
                body=message,
                author="bot"
            )
            
            # Update state
            self.state.update(conversation_sid, {'last_message_from': 'bot'})
            
        except Exception as e:
            logger.error(f"❌ Failed to send bot message: {e}")
            raise
    
    def send_human_message(self, conversation_sid: str, message: str, author: str):
        """Send message as human agent"""
        try:
            self.client.send_message(
                conversation_sid=conversation_sid,
                body=message,
                author=author
            )
            
            # Update state
            self.state.update(conversation_sid, {'last_message_from': 'human'})
            
        except Exception as e:
            logger.error(f"❌ Failed to send human message: {e}")
            raise


# Singleton
_manager: Optional[ConversationManager] = None


def get_conversation_manager() -> ConversationManager:
    """Get or create conversation manager singleton"""
    global _manager
    if _manager is None:
        _manager = ConversationManager()
    return _manager
