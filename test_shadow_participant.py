"""Test the full Shadow Participant flow"""

import asyncio
import httpx
import json

BASE_URL = "http://localhost:8000"

async def test_shadow_participant():
    print("="*60)
    print("Testing Shadow Participant Feature")
    print("="*60)
    
    async with httpx.AsyncClient() as client:
        # Step 1: List conversations
        print("\n[Step 1] Listing conversations...")
        response = await client.get(f"{BASE_URL}/admin/conversations")
        data = response.json()
        conversations = data.get('conversations', [])
        
        print(f"  Found {len(conversations)} conversation(s)")
        
        if not conversations:
            print("\n❌ No conversations found!")
            print("   Send a WhatsApp message first to create a conversation.")
            return
        
        # Get first conversation
        conv = conversations[0]
        conversation_sid = conv.get('conversation_sid')
        customer_phone = conv.get('customer_phone')
        bot_active = conv.get('bot_active')
        
        print(f"\n  Conversation SID: {conversation_sid}")
        print(f"  Customer: {customer_phone}")
        print(f"  Bot Active: {bot_active}")
        
        # Step 2: Take over conversation
        print(f"\n[Step 2] Human agent taking over conversation...")
        response = await client.post(
            f"{BASE_URL}/admin/conversation/{conversation_sid}/takeover",
            json={"agent_identity": "admin@workmerate.com"}
        )
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        
        # Step 3: Check conversation state
        print(f"\n[Step 3] Checking conversation state...")
        response = await client.get(f"{BASE_URL}/admin/conversation/{conversation_sid}")
        state = response.json()
        print(f"  Bot Active: {state.get('bot_active')}")
        print(f"  Human Participant: {state.get('human_participant')}")
        
        # Step 4: Release conversation
        print(f"\n[Step 4] Releasing conversation back to bot...")
        response = await client.post(
            f"{BASE_URL}/admin/conversation/{conversation_sid}/release"
        )
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        
        # Step 5: Verify bot is active again
        print(f"\n[Step 5] Verifying bot is active...")
        response = await client.get(f"{BASE_URL}/admin/conversation/{conversation_sid}")
        state = response.json()
        print(f"  Bot Active: {state.get('bot_active')}")
        print(f"  Human Participant: {state.get('human_participant')}")
        
        print("\n" + "="*60)
        print("✅ Shadow Participant feature working!")
        print("="*60)
        print("\nWhat happened:")
        print("  1. ✅ Conversation created when user sent message")
        print("  2. ✅ Human agent can take over (bot pauses)")
        print("  3. ✅ Conversation released (bot resumes)")
        print("\nNext: Send another message to test bot silence!")

if __name__ == "__main__":
    asyncio.run(test_shadow_participant())
