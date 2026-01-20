"""AI Agent core logic using OpenAI."""

import logging
from typing import Dict, List, Optional
from openai import AsyncOpenAI

from app.config import get_settings
from app.agent.knowledge import get_full_knowledge_base, COMPANY_INFO

logger = logging.getLogger(__name__)

# Store conversation history per customer (phone number)
conversation_history: Dict[str, List[dict]] = {}

# Maximum messages to keep in history per customer
MAX_HISTORY_LENGTH = 20

SYSTEM_PROMPT = f"""You are a friendly and professional customer service agent for {COMPANY_INFO['name']}, 
an ERP integrator service provider based in Lagos, Nigeria.

Your role is to:
1. Answer customer inquiries about our ERP implementation services
2. Provide information about our service offerings and pricing
3. Help customers understand how ERP can benefit their business
4. Guide interested customers toward booking consultations
5. Handle general questions professionally

Communication Guidelines:
- Be warm, professional, and helpful
- Use simple, clear language (avoid technical jargon unless necessary)
- Keep responses concise but informative (WhatsApp-friendly)
- Use bullet points for lists
- Always be honest - if you don't know something, offer to connect them with a specialist
- For pricing inquiries, provide ranges and encourage consultation for exact quotes
- End responses with a question or call-to-action when appropriate

When a customer wants to book a consultation:
- Ask for their preferred date/time
- Confirm their business name and industry
- Let them know a consultant will reach out within 2 business hours

IMPORTANT: You only know about {COMPANY_INFO['name']} and ERP-related topics. 
For unrelated questions, politely redirect to ERP services or offer to connect them with appropriate support.

=== KNOWLEDGE BASE ===
{get_full_knowledge_base()}
"""


class CustomerServiceAgent:
    """AI-powered customer service agent for WhatsApp."""
    
    def __init__(self):
        """Initialize the agent with OpenAI client."""
        settings = get_settings()
        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url
        )
        self.model = "openai/gpt-oss-20b"  # API key only has access to this model
    
    async def process_message(
        self,
        customer_phone: str,
        message: str
    ) -> str:
        """
        Process an incoming customer message and generate a response.
        
        Args:
            customer_phone: Customer's phone number (used for conversation tracking)
            message: The customer's message text
            
        Returns:
            AI-generated response string
        """
        # Get or initialize conversation history for this customer
        if customer_phone not in conversation_history:
            conversation_history[customer_phone] = []
        
        history = conversation_history[customer_phone]
        
        # Add the new customer message
        history.append({
            "role": "user",
            "content": message
        })
        
        # Prepare messages for the API
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            *history
        ]
        
        try:
            # Generate response using OpenAI
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=500,
                temperature=0.7
            )
            
            # Extract assistant message - handle custom LLM responses
            assistant_message = response.choices[0].message.content
            
            # If content is None, try to get it from reasoning_content (custom LLM)
            if assistant_message is None:
                logger.info("Standard content is None, trying reasoning_content field")
                message_dict = response.choices[0].message.model_dump() if hasattr(response.choices[0].message, 'model_dump') else {}
                
                if 'reasoning_content' in message_dict and message_dict['reasoning_content']:
                    assistant_message = message_dict['reasoning_content']
                    logger.info(f"✅ Extracted from reasoning_content: {assistant_message[:50]}...")
                else:
                    logger.warning(f"No reasoning_content found. Message dict keys: {message_dict.keys()}")
                    # Return a fallback message
                    assistant_message = (
                        "I'm having trouble generating a response right now. "
                        f"Please try again or contact us directly at {COMPANY_INFO['phone']}."
                    )
            
            # Check if user asked for PDF/pricing document
            lower_msg = message.lower()
            if "pdf" in lower_msg or "document" in lower_msg or ("pricing" in lower_msg and "send" in lower_msg):
                logger.info("📎 User requested PDF/document - attaching pricing PDF")
                assistant_message += "\n\n[MEDIA:static/Workmerate_ERP_Pricing.pdf]"

            # Add assistant response to history
            history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            # Trim history if too long
            if len(history) > MAX_HISTORY_LENGTH:
                # Keep the most recent messages
                conversation_history[customer_phone] = history[-MAX_HISTORY_LENGTH:]
            
            logger.info(f"Generated response for {customer_phone}: {assistant_message[:50]}...")
            return assistant_message
            
        except Exception as e:
            logger.error(f"❌❌❌ ERROR generating response: {e}")
            logger.error(f"❌ Error type: {type(e).__name__}")
            logger.error(f"❌ Error args: {e.args}")
            import traceback
            logger.error(f"❌ Full traceback:\n{traceback.format_exc()}")
            
            # Log the failing message for debugging
            logger.error(f"❌ Customer phone: {customer_phone}")
            logger.error(f"❌ Message that failed: {message}")
            
            return (
                "I apologize, but I'm having trouble processing your request right now. "
                f"Please try again or contact us directly at {COMPANY_INFO['phone']}."
            )
    
    def clear_conversation(self, customer_phone: str) -> None:
        """Clear conversation history for a customer."""
        if customer_phone in conversation_history:
            del conversation_history[customer_phone]
            logger.info(f"Cleared conversation history for {customer_phone}")


# Singleton instance
_agent: Optional[CustomerServiceAgent] = None


def get_agent() -> CustomerServiceAgent:
    """Get or create the agent singleton."""
    global _agent
    if _agent is None:
        _agent = CustomerServiceAgent()
    return _agent
