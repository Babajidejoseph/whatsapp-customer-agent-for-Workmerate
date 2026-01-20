"""Webhook endpoint for receiving Twilio WhatsApp messages."""

import logging
from datetime import datetime
from fastapi import APIRouter, HTTPException, BackgroundTasks, Form, Response
from pydantic import BaseModel

from app.twilio.client import get_twilio_client
from app.agent.core import get_agent
from app.conversations.manager import get_conversation_manager
from app.api.utils import _detect_handoff_request

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/webhook", tags=["webhook"])


async def process_and_respond(sender: str, message_text: str):
    """Process message and send response in background."""
    try:
        logger.info(f"🔵 Background task started for {sender}")
        logger.info(f"🔵 Message: '{message_text}'")
        
        # Get conversation manager
        conv_manager = get_conversation_manager()
        
        # Get or create conversation for this customer
        conversation_sid, is_new = conv_manager.get_or_create_customer_conversation(sender)
        logger.info(f"📋 Conversation: {conversation_sid} (new={is_new})")
        
        # Check if bot should respond (human might have taken over)
        if not conv_manager.should_bot_respond(conversation_sid):
            logger.info(f"🔇 Bot silenced - human agent handling conversation {conversation_sid}")
            return  # Don't send bot response
        
        # Check for handoff request
        if _detect_handoff_request(message_text):
            logger.info(f"👤 Handoff requested by user")
            response_text = (
                "I understand you'd like to speak with a human agent. "
                "Let me connect you with someone from our team..."
            )
            # Send notification (in production, would notify admins)
            logger.warning(f"⚠️  HANDOFF REQUEST from {sender} - Admin should take over conversation {conversation_sid}")
        else:
            # Get the agent
            logger.info(f"🔵 Getting agent instance...")
            agent = get_agent()
            logger.info(f"🔵 Agent instance obtained: {type(agent)}")
            
            # Process the message
            logger.info(f"🔵 Calling agent.process_message...")
            response_text = await agent.process_message(sender, message_text)
            logger.info(f"🔵 Agent response received: '{response_text[:50]}...'")
        
        # Send response via Twilio
        logger.info(f"🔵 Sending response via Twilio...")
        twilio_client = get_twilio_client()
        await twilio_client.send_whatsapp_message(
            to=sender,
            message=response_text
        )
        
        logger.info(f"✅ Responded to {sender}")
        
    except Exception as e:
        logger.error(f"❌ Error processing message from {sender}: {e}")
        logger.error(f"❌ Error type: {type(e).__name__}")
        import traceback
        logger.error(f"❌ Full traceback:\n{traceback.format_exc()}")


@router.post("/twilio")
async def receive_twilio_webhook(
    background_tasks: BackgroundTasks,
    From: str = Form(...),
    Body: str = Form(...),
) -> Response:
    """
    Receive incoming WhatsApp messages from Twilio webhook.
    
    Uses Twilio Conversations API to create real conversation SIDs.
    """
    logger.info(f"🔵 Received Twilio webhook from {From}")
    logger.info(f"🔵 Message: '{Body}'")
    
    try:
        # Get full conversation manager (Twilio Conversations API)
        from app.conversations.manager import get_conversation_manager
        conv_manager = get_conversation_manager()
        
        # Get or create Twilio conversation for this customer
        conversation_sid, is_new = conv_manager.get_or_create_customer_conversation(From)
        logger.info(f"📋 Twilio Conversation: {conversation_sid} (new={is_new})")
        
        # Record incoming message
        conv_manager.record_incoming_message(conversation_sid, Body)
        
        # Check if bot should respond (human might have taken over)
        if not conv_manager.should_bot_respond(conversation_sid):
            logger.info(f"🔇 Bot silenced - human agent handling conversation {conversation_sid}")
            # Return empty response, don't send bot message
            return Response(content="<Response/>", media_type="application/xml")
        
        # Check for handoff request
        if _detect_handoff_request(Body):
            logger.info(f"👤 Handoff requested by user")
            response_text = (
                "I understand you'd like to speak with a human agent. "
                "Let me connect you with someone from our team. "
                "Please hold on..."
            )
            logger.warning(f"⚠️  HANDOFF REQUEST from {From} - Admin should take over conversation {conversation_sid}")
        else:
            # Process message with AI agent
            logger.info(f"🔵 Getting agent instance...")
            agent = get_agent()
            logger.info(f"🔵 Agent obtained, processing message...")
            
            response_text = await agent.process_message(From, Body)
            logger.info(f"✅ Agent generated response: '{response_text[:50]}...'")
        
        # Check for media tag
        media_url = None
        if "[MEDIA:" in response_text:
            try:
                start = response_text.find("[MEDIA:")
                end = response_text.find("]", start)
                if end != -1:
                    media_path = response_text[start+7:end]
                    # Remove tag from text
                    response_text = response_text.replace(f"[MEDIA:{media_path}]", "").strip()
                    
                    # Construct full URL
                    from app.config import get_settings
                    settings = get_settings()
                    base = settings.base_url.rstrip('/')
                    path = media_path.lstrip('/')
                    media_url = f"{base}/{path}"
                    logger.info(f"📎 Found media attachment: {media_url}")
            except Exception as e:
                logger.error(f"❌ Error extracting media: {e}")

        # SHADOW PARTICIPANT MODE: Store response for approval instead of auto-sending
        from app.conversations.state import get_conversation_state
        state_manager = get_conversation_state()
        
        # Store pending response WITH customer query for context
        state_manager.update(conversation_sid, {
            'pending_response': {
                'message': response_text,
                'media_url': media_url,
                'generated_at': datetime.utcnow().isoformat(),
                'approved': False,
                'customer_query': Body  # Store what the customer asked
            }
        })
        
        logger.info(f"⏸️  Bot response PENDING approval in admin dashboard")
        logger.info(f"   Response preview: '{response_text[:60]}...'")
        
        # DON'T send to customer - wait for admin approval
        # Admin will approve/edit/reject from dashboard
        
    except Exception as e:
        logger.error(f"❌ Error processing webhook: {e}")
        import traceback
        logger.error(f"❌ Traceback:\n{traceback.format_exc()}")
    
    # Return empty TwiML response to Twilio
    return Response(content="<Response/>", media_type="application/xml")


@router.get("/health")
async def webhook_health():
    """Health check for webhook endpoint."""
    return {"status": "healthy", "endpoint": "webhook"}
