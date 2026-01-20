"""Test webhook with realistic message"""
import asyncio
import httpx

async def test_webhook():
    print("Sending test message to webhook...")
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            "http://localhost:8000/webhook/twilio",
            data={
                "From": "whatsapp:+2348012345678",
                "Body": "Hello, can you tell me about your ERP implementation services?"
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        
        print(f"Webhook Status: {response.status_code}")
        print(f"Webhook Response: {response.text}")
    
    # Wait for background task to complete
    print("\nWaiting 10 seconds for agent to process and 'send' response...")
    await asyncio.sleep(10)
    print("\nCheck the server logs above to see the generated response!")

asyncio.run(test_webhook())
