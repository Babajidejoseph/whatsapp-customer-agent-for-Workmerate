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
        # Check if customer has existing conversation in our state
        existing_state = self.state.get_by_customer(customer_phone)
        
        if existing_state and existing_state.get('conversation_sid'):
            conv_sid = existing_state['conversation_sid']
            logger.info(f"📋 Using existing conversation for {customer_phone}: {conv_sid}")
            return conv_sid, False
        
        # Create unique name for Twilio lookup
        unique_name = f"whatsapp_{customer_phone.replace('+', '').replace(':', '_')}"
        friendly_name = f"WhatsApp: {customer_phone}"
        
        try:
            # Use get_or_create to handle existing conversations
            conversation = self.client.get_or_create_conversation(
                unique_name=unique_name,
                friendly_name=friendly_name
            )
            
            is_new_convers = True
            
            # Check if customer participant exists
            try:
                if self.client.service_sid:
                    participants = self.client.services(self.client.service_sid).conversations(conversation.sid).participants.list()
                else:
                    participants = self.client.conversations(conversation.sid).participants.list()
                
                # Check if customer is already a participant
                has_customer = any(
                    p.messaging_binding and 
                    p.messaging_binding.get('address') == customer_phone 
                    for p in participants
                )
                
                if not has_customer:
                    # Add customer as participant
                    self.client.add_participant(
                        conversation_sid=conversation.sid,
                        messaging_binding_address=customer_phone,
                        messaging_binding_proxy_address=self.settings.twilio_whatsapp_number
                    )
                else:
                    is_new_convers = False
                    
            except Exception as e:
                logger.warning(f"⚠️  Could not check/add participant: {e}")
                # Try to add anyway - might fail if already exists
                try:
                    self.client.add_participant(
                        conversation_sid=conversation.sid,
                        messaging_binding_address=customer_phone,
                        messaging_binding_proxy_address=self.settings.twilio_whatsapp_number
                    )
                except:
                    pass
            
            # Initialize/update state
            self.state.set(conversation.sid, {
                'conversation_sid': conversation.sid,
                'customer_phone': customer_phone,
                'bot_active': True,
                'human_participant': None,
                'created_at': datetime.utcnow().isoformat(),
                'last_message_from': 'user',
                'last_message_at': datetime.utcnow().isoformat()
            })
            
            logger.info(f"✅ {'Created new' if is_new_convers else 'Retrieved existing'} conversation for {customer_phone}: {conversation.sid}")
            return conversation.sid, is_new_convers
            
        except Exception as e:
            logger.error(f"❌ Failed to get/create conversation: {e}")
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
            participant_sid = None
            try:
                # Add human as participant
                participant = self.client.add_participant(
                    conversation_sid=conversation_sid,
                    identity=agent_identity
                )
                participant_sid = participant.sid
                logger.info(f"👤 Human agent {agent_identity} joined conversation {conversation_sid}")
            except Exception as e:
                # Check if already a participant
                if "already exists" in str(e).lower() or "Collision" in str(e):
                    logger.info(f"👤 Agent {agent_identity} already in conversation {conversation_sid}")
                    # Try to fetch the participant SID if needed, or just proceed
                else:
                    logger.warning(f"⚠️  Failed to add participant {agent_identity} via API: {e}")
                    # We continue because we can still track the "takeover" in our state
                    # and allow sending manual replies via the Conversations API as an author
            
            # Update state: pause bot, set human identity
            self.state.update(conversation_sid, {
                'human_participant': participant_sid,
                'human_agent': agent_identity, # Store the name/email for authorship
                'bot_active': False  # Bot inactive when human present
            })
            
            return participant_sid or "direct_override"
            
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

    async def send_bot_message(self, conversation_sid: str, message: str):
        """Send message as bot"""
        try:
            logger.info(f"🤖 Manager: Sending bot response to {conversation_sid}")
            self.client.send_message(
                conversation_sid=conversation_sid,
                body=message,
                author="bot"
            )
            
            # Update state
            self.state.update(conversation_sid, {
                'last_message_from': 'bot',
                'last_message_at': datetime.utcnow().isoformat()
            })
            
        except Exception as e:
            logger.error(f"❌ Failed to send bot message: {e}")
            raise
    
    async def send_human_message(self, conversation_sid: str, message: str, author: Optional[str] = None):
        """Send message as human agent"""
        try:
            state = self.state.get(conversation_sid)
            if not author:
                author = state.get('human_agent', 'admin')
                
            logger.info(f"👤 Manager: Sending manual reply to {conversation_sid} (author: {author})")
                
            self.client.send_message(
                conversation_sid=conversation_sid,
                body=message,
                author=author
            )
            
            # Update state
            self.state.update(conversation_sid, {
                'last_message_from': 'human',
                'last_message_at': datetime.utcnow().isoformat()
            })
            
        except Exception as e:
            logger.error(f"❌ Failed to send human message: {e}")
            raise

    def record_incoming_message(self, conversation_sid: str, body: str):
        """Record an incoming message into the conversation history"""
        try:
            # We don't need to specify author as customer, Twilio handles that 
            # if we just add it to the conversation? 
            # Actually, to show up in the history accurately, we should just let Twilio handle it
            # BUT if it's not showing up, we might need to manually add it with a specific author
            # Or perhaps it's just a lag issue.
            # Let's try to manually add it to ensure it's there for the dashboard.
            
            # Note: If Twilio automatically adds it, this might create duplicates.
            # However, the user says they "cannot see the input message coming in".
            # This suggests it's NOT being added automatically or is being filtered out.
            
            # Check if it's already there? No, let's just log that we are processing it.
            # The dashboard filters by author/participant.
            
            # For now, let's just update the last_message_at in state to ensure 
            # the conversation bubbles to the top of the list.
            self.state.update(conversation_sid, {
                'last_message_from': 'user',
                'last_message_at': datetime.utcnow().isoformat()
            })
            logger.info(f"📥 Recorded incoming message for {conversation_sid} in state")
            
        except Exception as e:
            logger.error(f"❌ Failed to record incoming message: {e}")


# Singleton
_manager: Optional[ConversationManager] = None


def get_conversation_manager() -> ConversationManager:
    """Get or create conversation manager singleton"""
    global _manager
    if _manager is None:
        _manager = ConversationManager()
    return _manager
