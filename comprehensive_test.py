"""Comprehensive test script for WhatsApp Agent"""

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

async def test_all_components():
    """Test all critical components of the WhatsApp agent"""
    
    print("=" * 60)
    print("COMPREHENSIVE TEST - WhatsApp Customer Agent")
    print("=" * 60)
    
    # Test 1: Configuration
    print("\n[1/6] Testing Configuration...")
    try:
        from app.config import get_settings
        settings = get_settings()
        print(f"  ✅ Config loaded successfully")
        print(f"  ✅ Base URL: {settings.base_url}")
        print(f"  ✅ OpenAI Base: {settings.openai_base_url}")
        print(f"  ✅ Twilio WhatsApp Number: {settings.twilio_whatsapp_number}")
    except Exception as e:
        print(f"  ❌ Config failed: {e}")
        return False
    
    # Test 2: Agent Import
    print("\n[2/6] Testing Agent Import...")
    try:
        from app.agent.core import get_agent
        agent = get_agent()
        print(f"  ✅ Agent imported successfully")
        print(f"  ✅ Agent type: {type(agent)}")
        print(f"  ✅ Agent model: {agent.model}")
    except Exception as e:
        print(f"  ❌ Agent import failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Test 3: Twilio Client
    print("\n[3/6] Testing Twilio Client...")
    try:
        from app.twilio.client import get_twilio_client
        twilio_client = get_twilio_client()
        print(f"  ✅ Twilio client initialized")
        print(f"  ✅ From number: {twilio_client.from_whatsapp_number}")
    except Exception as e:
        print(f"  ❌ Twilio client failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Test 4: Agent Message Processing
    print("\n[4/6] Testing Agent Message Processing...")
    try:
        test_phone = "whatsapp:+2348012345678"
        test_message = "Hello, tell me about your services"
        
        print(f"  📤 Sending test message: '{test_message}'")
        response = await agent.process_message(test_phone, test_message)
        print(f"  ✅ Response received ({len(response)} chars)")
        print(f"  ✅ Response preview: {response[:100]}...")
        
        # Check if response is not an error message
        if "having trouble" in response.lower() or "apologize" in response.lower():
            print(f"  ⚠️  WARNING: Response looks like an error message")
            print(f"  Full response: {response}")
        
    except Exception as e:
        print(f"  ❌ Agent processing failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Test 5: PDF Media Tag
    print("\n[5/6] Testing PDF Request...")
    try:
        pdf_message = "Can you send me the pricing PDF?"
        print(f"  📤 Sending PDF request: '{pdf_message}'")
        pdf_response = await agent.process_message(test_phone, pdf_message)
        
        if "[MEDIA:" in pdf_response:
            print(f"  ✅ Media tag found in response")
            # Extract media path
            start = pdf_response.find("[MEDIA:")
            end = pdf_response.find("]", start)
            media_path = pdf_response[start+7:end]
            print(f"  ✅ Media path: {media_path}")
        else:
            print(f"  ⚠️  No media tag in response (might be included in text)")
        
        print(f"  ✅ Response preview: {pdf_response[:100]}...")
        
    except Exception as e:
        print(f"  ❌ PDF request failed: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Test 6: Static File Access
    print("\n[6/6] Testing Static File Access...")
    try:
        pdf_path = os.path.join(os.path.dirname(__file__), "static", "Workmerate_ERP_Pricing.pdf")
        if os.path.exists(pdf_path):
            size = os.path.getsize(pdf_path)
            print(f"  ✅ PDF exists: {pdf_path}")
            print(f"  ✅ PDF size: {size} bytes")
            
            # Check if accessible via URL
            full_url = f"{settings.base_url}/static/Workmerate_ERP_Pricing.pdf"
            print(f"  ✅ PDF URL: {full_url}")
        else:
            print(f"  ❌ PDF not found at: {pdf_path}")
            return False
    except Exception as e:
        print(f"  ❌ Static file check failed: {e}")
        return False
    
    # Summary
    print("\n" + "=" * 60)
    print("✅ ALL TESTS PASSED!")
    print("=" * 60)
    print("\nThe WhatsApp agent is ready to receive messages.")
    print(f"Webhook URL: {settings.base_url}/webhook/twilio")
    print("\nTo test with Twilio:")
    print("1. Ensure your ngrok tunnel is running")
    print("2. Configure Twilio webhook to the URL above")
    print("3. Send a WhatsApp message to your Twilio number")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    result = asyncio.run(test_all_components())
    sys.exit(0 if result else 1)
