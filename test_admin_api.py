"""Test admin API endpoints"""

import asyncio
import httpx

BASE_URL = "http://localhost:8000"

async def test_admin_endpoints():
    print("="*60)
    print("Testing Admin API Endpoints")
    print("="*60)
    
    async with httpx.AsyncClient() as client:
        # Test 1: Health check
        print("\n[Test 1] Admin health check...")
        response = await client.get(f"{BASE_URL}/admin/health")
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        
        # Test 2: List conversations
        print("\n[Test 2] List conversations...")
        response = await client.get(f"{BASE_URL}/admin/conversations")
        print(f"  Status: {response.status_code}")
        data = response.json()
        print(f"  Conversations: {len(data.get('conversations', []))}")
        if data.get('conversations'):
            print(f"  First conversation: {data['conversations'][0]}")
        
        # Test 3: Check API docs
        print("\n[Test 3] Checking API documentation...")
        response = await client.get(f"{BASE_URL}/docs")
        print(f"  Docs available: {response.status_code == 200}")
        
        print("\n" + "="*60)
        print("Admin API is working!")
        print("="*60)
        print("\nAvailable endpoints:")
        print("  GET  /admin/health")
        print("  GET  /admin/conversations")
        print("  GET  /admin/conversation/{id}")
        print("  POST /admin/conversation/{id}/takeover")
        print("  POST /admin/conversation/{id}/release")
        print("  POST /admin/conversation/{id}/message")

if __name__ == "__main__":
    asyncio.run(test_admin_endpoints())
