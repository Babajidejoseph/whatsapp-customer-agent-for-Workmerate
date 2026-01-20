"""Check which models are available for the API key"""

import asyncio
import httpx

async def check_models():
    api_key = "sk-mhOCLLmm0o8AcVr-kkVp9g"
    base_url = "http://app.ai-grid.io:4000/v1"
    
    print("Checking available models...")
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.get(
                f"{base_url}/models",
                headers={"Authorization": f"Bearer {api_key}"}
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"\nAvailable models:")
                if 'data' in data:
                    for model in data['data']:
                        print(f"  - {model.get('id', 'unknown')}")
                else:
                    print(data)
            else:
                print(f"Error: {response.status_code}")
                print(response.text)
                
        except Exception as e:
            print(f"Error: {e}")

asyncio.run(check_models())
