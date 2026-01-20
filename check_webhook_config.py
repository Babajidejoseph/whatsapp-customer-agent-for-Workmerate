"""Check if webhook is being called by monitoring requests"""

import time
from datetime import datetime

print("="*60)
print("WEBHOOK MONITORING INSTRUCTIONS")
print("="*60)
print()
print("Your webhook URL should be:")
print("https://distant-vaughn-noninitially.ngrok-free.dev/webhook/twilio")
print()
print("In Twilio Console:")
print("1. Go to: Messaging > Settings > WhatsApp Sandbox")
print("2. Check 'WHEN A MESSAGE COMES IN' field")
print("3. It should be set to the URL above")
print()
print("To test if Twilio is calling your webhook:")
print("1. Watch your uvicorn terminal")
print("2. Send a WhatsApp message")
print("3. Look for: INFO: ... POST /webhook/twilio")
print()
print("If you DON'T see that line, Twilio isn't calling your webhook!")
print("="*60)
