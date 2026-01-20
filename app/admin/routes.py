"""Admin routes for managing conversations and human handoff"""

import logging
from datetime import datetime
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import os

from app.conversations.state import get_conversation_state

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/admin", tags=["admin"])


@router.get("/", response_class=HTMLResponse)
async def admin_dashboard():
    """Serve the admin dashboard HTML"""
    dashboard_path = os.path.join("static", "admin", "dashboard.html")
    try:
        with open(dashboard_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return "<h1>Dashboard not found</h1><p>Please ensure static/admin/dashboard.html exists</p>"


class TakeoverRequest(BaseModel):
    """Request to take over a conversation"""
    agent_identity: str  # Email or ID of human agent


class ReleaseRequest(BaseModel):
    """Request to release conversation back to bot"""
    pass


class SendReplyRequest(BaseModel):
    """Send reply as human agent"""
    message: str


@router.get("/conversations")
async def list_conversations():
    """
    List all active conversations
    
    Returns:
        List of conversation states
    """
    try:
        state_manager = get_conversation_state()
        
        # Get all conversations from state
        conversations = []
        if state_manager.redis_client:
            # Redis: scan all conversation keys
            for key in state_manager.redis_client.scan_iter("conv:*"):
                conv_data = state_manager.redis_client.get(key)
                if conv_data:
                    import json
                    conversations.append(json.loads(conv_data))
        else:
            # In-memory
            conversations = list(state_manager.memory_store.values())
        
        logger.info(f"📋 Retrieved {len(conversations)} conversations")
        return {"conversations": conversations}
        
    except Exception as e:
        logger.error(f"❌ Error listing conversations: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/conversation/{conversation_sid}")
async def get_conversation(conversation_sid: str):
    """
    Get specific conversation details including message history from Twilio
    
    Args:
        conversation_sid: Twilio Conversation SID
        
    Returns:
        Conversation state with messages
    """
    try:
        from app.conversations.client import get_conversations_client
        state_manager = get_conversation_state()
        
        # Get state
        state = state_manager.get(conversation_sid)
        
        if not state:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        # Fetch messages from Twilio Conversations API
        try:
            client = get_conversations_client()
            if client.service_sid:
                conv = client.services(client.service_sid).conversations(conversation_sid)
            else:
                conv = client.conversations(conversation_sid)
            
            # Get all participants to identify customer
            participants = conv.participants.list()
            customer_participant_sid = None
            for p in participants:
                # Customer has messaging_binding (WhatsApp)
                if p.messaging_binding and p.messaging_binding.get('address') == state.get('customer_phone'):
                    customer_participant_sid = p.sid
                    break
            
            # Fetch messages
            twilio_messages = conv.messages.list(limit=100)
            
            # Convert to our format
            messages = []
            for msg in twilio_messages:
                # Determine sender type
                author = msg.author
                participant_sid = getattr(msg, 'participant_sid', None)
                
                # PRIORITY ORDER for sender detection:
                is_customer = (participant_sid == customer_participant_sid) or \
                              (author == state.get('customer_phone')) or \
                              (author and state.get('customer_phone') and author in state.get('customer_phone'))
                
                if is_customer:
                    sender = 'user'
                elif author == 'bot' or author == state.get('bot_identity'):
                    sender = 'bot'
                elif (participant_sid and participant_sid == state.get('human_participant')) or \
                     (author and author == state.get('human_agent')) or \
                     (author and author not in ['system', '', 'bot']):
                    sender = 'human'
                else:
                    sender = 'user'
                
                logger.debug(f"  Msg: author={author}, p_sid={participant_sid} -> sender={sender}")
                
                messages.append({
                    'sender': sender,
                    'message': msg.body or '',
                    'timestamp': msg.date_created.isoformat() if msg.date_created else datetime.utcnow().isoformat()
                })
            
            # Sort messages chronologically (oldest at top, newest at bottom)
            messages.sort(key=lambda x: x['timestamp'])
            
            state['messages'] = messages
            state['conversation_id'] = conversation_sid  # Ensure both are present
            state['conversation_sid'] = conversation_sid
            logger.info(f"📋 Retrieved {len(messages)} messages from Twilio for {conversation_sid}")
            logger.info(f"   Customer participant SID: {customer_participant_sid}")
            logger.info(f"   Message breakdown: {sum(1 for m in messages if m['sender']=='user')} user, {sum(1 for m in messages if m['sender']=='bot')} bot, {sum(1 for m in messages if m['sender']=='human')} human")
            
        except Exception as e:
            logger.error(f"❌ Error fetching messages from Twilio: {e}")
            import traceback
            logger.error(traceback.format_exc())
            # Fallback to empty messages
            state['messages'] = []
        
        return state
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error getting conversation: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/conversation/{conversation_id}/takeover")
async def takeover_conversation(
    conversation_id: str,
    request: TakeoverRequest
):
    """
    Human agent takes over conversation
    
    Args:
        conversation_id: Conversation SID
        request: Takeover request with agent identity
        
    Returns:
        Success message
    """
    try:
        from app.conversations.manager import get_conversation_manager
        conv_manager = get_conversation_manager()
        
        # Add human agent (Twilio Conversations API)
        participant_sid = conv_manager.add_human_agent(
            conversation_sid=conversation_id,
            agent_identity=request.agent_identity
        )
        
        logger.info(f"👤 Human agent {request.agent_identity} took over {conversation_id}")
        
        return {
            "status": "success",
            "message": f"Agent {request.agent_identity} now handling conversation",
            "participant_sid": participant_sid,
            "bot_active": False,
            "human_agent": request.agent_identity
        }
        
    except Exception as e:
        logger.error(f"❌ Error taking over conversation: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/conversation/{conversation_id}/release")
async def release_conversation(conversation_id: str):
    """
    Release conversation back to bot
    
    Args:
        conversation_id: Conversation SID
        
    Returns:
        Success message
    """
    try:
        from app.conversations.manager import get_conversation_manager
        conv_manager = get_conversation_manager()
        
        # Remove human agent (Twilio Conversations API)
        conv_manager.remove_human_agent(conversation_id)
        
        logger.info(f"🤖 Bot resumed for conversation {conversation_id}")
        
        return {
            "status": "success",
            "message": "Conversation released back to bot",
            "bot_active": True
        }
        
    except Exception as e:
        logger.error(f"❌ Error releasing conversation: {e}")
        raise HTTPException(status_code=500, detail=str(e))



@router.post("/conversation/{conversation_id}/reply")
async def send_reply(
    conversation_id: str,
    request: SendReplyRequest
):
    """
    Send reply as human agent
    
    Args:
        conversation_id: Conversation SID
        request: Reply message
        
    Returns:
        Success message
    """
    try:
        from app.conversations.manager import get_conversation_manager
        state_manager = get_conversation_state()
        
        conv_manager = get_conversation_manager()
        
        # Get conversation state
        state = state_manager.get(conversation_id)
        if not state:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        human_agent = state.get('human_agent', 'Admin')
        
        # Send via Twilio Conversations API (which also sends via WhatsApp)
        conv_manager.send_human_message(
            conversation_sid=conversation_id,
            message=request.message,
            author=human_agent
        )
        
        logger.info(f"💬 Human reply sent via Conversations API")
        
        return {
            "status": "success",
            "message": "Reply sent"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error sending reply: {e}")
        raise HTTPException(status_code=500, detail=str(e))


class ApproveResponseRequest(BaseModel):
    """Approve pending response (optionally edited)"""
    message: str | None = None  # If provided, send this instead of pending


@router.post("/conversation/{conversation_id}/approve")
async def approve_response(
    conversation_id: str,
    request: ApproveResponseRequest | None = None
):
    """
    Approve and send pending bot response
    
    Args:
        conversation_id: Conversation SID
        request: Optional - provide edited message to send instead
        
    Returns:
        Success message
    """
    try:
        from app.conversations.manager import get_conversation_manager
        from app.twilio.client import get_twilio_client
        state_manager = get_conversation_state()
        
        # Get conversation state
        state = state_manager.get(conversation_id)
        if not state:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        # Get pending response
        pending = state.get('pending_response')
        if not pending:
            raise HTTPException(status_code=400, detail="No pending response to approve")
        
        # Use edited message if provided, otherwise use pending
        message_to_send = request.message if (request and request.message) else pending['message']
        media_url = pending.get('media_url')
        customer_phone = state.get('customer_phone')
        
        # Send via Twilio Conversations API
        conv_manager = get_conversation_manager()
        conv_manager.send_bot_message(conversation_id, message_to_send)
        
        # If there's media, send separately
        if media_url:
            twilio_client = get_twilio_client()
            await twilio_client.send_whatsapp_message(
                to=customer_phone,
                message="",
                media_url=media_url
            )
        
        # Clear pending response
        state_manager.update(conversation_id, {'pending_response': None})
        
        logger.info(f"✅ Approved and sent bot response to {customer_phone}")
        
        return {
            "status": "success",
            "message": "Response sent to customer"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error approving response: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/conversation/{conversation_id}/reject")
async def reject_response(conversation_id: str):
    """
    Reject pending bot response (don't send)
    
    Args:
        conversation_id: Conversation SID
        
    Returns:
        Success message
    """
    try:
        state_manager = get_conversation_state()
        
        # Get conversation state
        state = state_manager.get(conversation_id)
        if not state:
            raise HTTPException(status_code=404, detail="Conversation not found")
        
        # Clear pending response
        state_manager.update(conversation_id, {'pending_response': None})
        
        logger.info(f"❌ Rejected pending response for {conversation_id}")
        
        return {
            "status": "success",
            "message": "Pending response rejected"
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"❌ Error rejecting response: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def admin_health():
    """Health check for admin endpoints"""
    return {"status": "healthy", "endpoint": "admin"}
