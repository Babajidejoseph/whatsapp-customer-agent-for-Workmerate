"""Test if the webhook is actually using the new model"""
import asyncio
import httpx

async def test_webhook():
    print("Testing webhook endpoint...")
    
    # Wait a moment for any background task to complete
    await asyncio.sleep(2)
    
    # Send a test message
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            "http://localhost:8000/webhook/twilio",
            data={
                "From": "whatsapp:+2348012345678",
                "Body": "Hello, what services do you offer?"
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        
        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")
    
    # Wait for background task
    print("\nWaiting 5 seconds for background task...")
    await asyncio.sleep(5)
    print("Check your WhatsApp or the terminal logs to see if it worked!")

asyncio.run(test_webhook())
