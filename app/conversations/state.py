"""Conversation state management

Stores conversation state (bot_active, human_participant, etc.).
Falls back to in-memory storage if Redis is unavailable.
"""

import logging
from typing import Optional, Dict
import json

logger = logging.getLogger(__name__)

# Try to use Redis, fallback to in-memory
try:
    import redis
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False
    logger.warning("⚠️  Redis not available, using in-memory state storage")


class ConversationState:
    """Manage conversation state"""
    
    def __init__(self, redis_url: Optional[str] = None):
        """
        Initialize state storage
        
        Args:
            redis_url: Redis connection URL (optional)
        """
        self.redis_client = None
        self.memory_store: Dict[str, dict] = {}  # Fallback storage
        
        if REDIS_AVAILABLE and redis_url:
            try:
                self.redis_client = redis.from_url(redis_url, decode_responses=True)
                self.redis_client.ping()  # Test connection
                logger.info("✅ Connected to Redis for state storage")
            except Exception as e:
                logger.warning(f"⚠️  Redis connection failed, using in-memory: {e}")
                self.redis_client = None
        else:
            logger.info("📝 Using in-memory state storage")
    
    def _get_key(self, conversation_sid: str) -> str:
        """Get Redis key for conversation"""
        return f"conv:{conversation_sid}"
    
    def get(self, conversation_sid: str) -> Optional[dict]:
        """Get conversation state"""
        if self.redis_client:
            try:
                data = self.redis_client.get(self._get_key(conversation_sid))
                return json.loads(data) if data else None
            except Exception as e:
                logger.error(f"❌ Redis get error: {e}")
                return None
        else:
            return self.memory_store.get(conversation_sid)
    
    def set(self, conversation_sid: str, state: dict):
        """Set conversation state"""
        if self.redis_client:
            try:
                self.redis_client.set(
                    self._get_key(conversation_sid),
                    json.dumps(state)
                )
            except Exception as e:
                logger.error(f"❌ Redis set error: {e}")
        else:
            self.memory_store[conversation_sid] = state
    
    def update(self, conversation_sid: str, updates: dict):
        """Update specific fields in conversation state"""
        state = self.get(conversation_sid) or {}
        state.update(updates)
        self.set(conversation_sid, state)
    
    def delete(self, conversation_sid: str):
        """Delete conversation state"""
        if self.redis_client:
            try:
                self.redis_client.delete(self._get_key(conversation_sid))
            except Exception as e:
                logger.error(f"❌ Redis delete error: {e}")
        else:
            self.memory_store.pop(conversation_sid, None)
    
    def get_by_customer(self, customer_phone: str) -> Optional[dict]:
        """Get conversation state by customer phone"""
        # Search through all conversations
        if self.redis_client:
            try:
                for key in self.redis_client.scan_iter("conv:*"):
                    data = self.redis_client.get(key)
                    if data:
                        state = json.loads(data)
                        if state.get('customer_phone') == customer_phone:
                            return state
            except Exception as e:
                logger.error(f"❌ Redis search error: {e}")
        else:
            for conv_sid, state in self.memory_store.items():
                if state.get('customer_phone') == customer_phone:
                    return state
        
        return None
    
    def is_bot_active(self, conversation_sid: str) -> bool:
        """Check if bot should respond to this conversation"""
        state = self.get(conversation_sid)
        return state.get('bot_active', True) if state else True
    
    def set_bot_active(self, conversation_sid: str, active: bool):
        """Set bot active state"""
        self.update(conversation_sid, {'bot_active': active})
    
    def set_human_participant(
        self,
        conversation_sid: str,
        participant_sid: Optional[str]
    ):
        """Set human participant SID (or None if no human)"""
        self.update(conversation_sid, {
            'human_participant': participant_sid,
            'bot_active': participant_sid is None  # Bot inactive when human present
        })


# Singleton
_state: Optional[ConversationState] = None


def get_conversation_state(redis_url: Optional[str] = None) -> ConversationState:
    """Get or create conversation state manager"""
    global _state
    if _state is None:
        _state = ConversationState(redis_url)
    return _state
