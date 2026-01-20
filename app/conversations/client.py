"""Twilio Conversations API client"""

import logging
from typing import Optional
from twilio.rest import Client
from twilio.rest.conversations.v1.conversation import ConversationInstance

from app.config import get_settings

logger = logging.getLogger(__name__)


class ConversationsClient:
    """Client for Twilio Conversations API"""
    
    def __init__(self):
        """Initialize Conversations client"""
        settings = get_settings()
        self.client = Client(
            settings.twilio_account_sid,
            settings.twilio_auth_token
        )
        self.conversations = self.client.conversations.v1.conversations
        self.services = self.client.conversations.v1.services
        
        # Service SID - will be set via config or use default conversations
        self.service_sid = getattr(settings, 'twilio_conversations_service_sid', None)
    
    def create_conversation(
        self,
        friendly_name: str,
        unique_name: Optional[str] = None
    ) -> ConversationInstance:
        """
        Create a new conversation
        
        Args:
            friendly_name: Human-readable name
            unique_name: Unique identifier (optional)
            
        Returns:
            Created conversation instance
        """
        try:
            if self.service_sid:
                # Use Conversation Service
                conversation = self.services(self.service_sid).conversations.create(
                    friendly_name=friendly_name,
                    unique_name=unique_name
                )
            else:
                # Use default conversations
                conversation = self.conversations.create(
                    friendly_name=friendly_name,
                    unique_name=unique_name
                )
            
            logger.info(f"✅ Created conversation: {conversation.sid}")
            return conversation
            
        except Exception as e:
            logger.error(f"❌ Failed to create conversation: {e}")
            raise
    
    def get_conversation(self, conversation_sid: str) -> ConversationInstance:
        """Get conversation by SID"""
        try:
            if self.service_sid:
                return self.services(self.service_sid).conversations(conversation_sid).fetch()
            else:
                return self.conversations(conversation_sid).fetch()
        except Exception as e:
            logger.error(f"❌ Failed to get conversation {conversation_sid}: {e}")
            raise
    
    def get_or_create_conversation(
        self,
        unique_name: str,
        friendly_name: str
    ) -> ConversationInstance:
        """Get existing conversation or create new one"""
        try:
            # Try to get existing
            if self.service_sid:
                conversations_list = self.services(self.service_sid).conversations.list(limit=1)
            else:
                conversations_list = self.conversations.list(unique_name=unique_name, limit=1)
            
            if conversations_list:
                logger.info(f"📋 Found existing conversation: {conversations_list[0].sid}")
                return conversations_list[0]
            
            # Create new
            return self.create_conversation(friendly_name, unique_name)
            
        except Exception as e:
            logger.error(f"❌ Failed to get/create conversation: {e}")
            raise
    
    def add_participant(
        self,
        conversation_sid: str,
        identity: Optional[str] = None,
        messaging_binding_address: Optional[str] = None,
        messaging_binding_proxy_address: Optional[str] = None
    ):
        """
        Add participant to conversation
        
        Args:
            conversation_sid: Conversation SID
            identity: Participant identity (for chat users)
            messaging_binding_address: Phone number (for SMS/WhatsApp)
            messaging_binding_proxy_address: Twilio number
        """
        try:
            if self.service_sid:
                conv = self.services(self.service_sid).conversations(conversation_sid)
            else:
                conv = self.conversations(conversation_sid)
            
            participant_params = {}
            if identity:
                participant_params['identity'] = identity
            
            # For WhatsApp/SMS participants, use messaging_binding object
            if messaging_binding_address and messaging_binding_proxy_address:
                participant_params['messaging_binding'] = {
                    'address': messaging_binding_address,
                    'proxy_address': messaging_binding_proxy_address
                }
            
            participant = conv.participants.create(**participant_params)
            logger.info(f"✅ Added participant to conversation {conversation_sid}: {participant.sid}")
            return participant
            
        except Exception as e:
            logger.error(f"❌ Failed to add participant: {e}")
            raise
    
    def remove_participant(self, conversation_sid: str, participant_sid: str):
        """Remove participant from conversation"""
        try:
            if self.service_sid:
                conv = self.services(self.service_sid).conversations(conversation_sid)
            else:
                conv = self.conversations(conversation_sid)
            
            conv.participants(participant_sid).delete()
            logger.info(f"✅ Removed participant {participant_sid} from conversation")
            
        except Exception as e:
            logger.error(f"❌ Failed to remove participant: {e}")
            raise
    
    def send_message(
        self,
        conversation_sid: str,
        body: str,
        author: Optional[str] = None
    ):
        """Send message to conversation"""
        try:
            if self.service_sid:
                conv = self.services(self.service_sid).conversations(conversation_sid)
            else:
                conv = self.conversations(conversation_sid)
            
            message_params = {'body': body}
            if author:
                message_params['author'] = author
            
            message = conv.messages.create(**message_params)
            logger.info(f"✅ Sent message to conversation {conversation_sid}")
            return message
            
        except Exception as e:
            logger.error(f"❌ Failed to send message: {e}")
            raise


# Singleton
_client: Optional[ConversationsClient] = None


def get_conversations_client() -> ConversationsClient:
    """Get or create Conversations client singleton"""
    global _client
    if _client is None:
        _client = ConversationsClient()
    return _client
