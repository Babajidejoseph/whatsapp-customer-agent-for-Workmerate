# Twilio WhatsApp Setup Guide

## ✅ Current Status

Your WhatsApp Customer Service Agent is **LIVE** and ready to receive messages!

- **FastAPI Server**: Running on `http://localhost:8000`
- **Ngrok Tunnel**: `https://distant-vaughn-noninitially.ngrok-free.dev`
- **Webhook Endpoint**: `https://distant-vaughn-noninitially.ngrok-free.dev/webhook/twilio`

## 📋 Twilio Configuration Steps

### Step 1: Configure Twilio Webhook

1. Go to [Twilio Console → Messaging → Try it out → WhatsApp Sandbox Settings](https://console.twilio.com/us1/develop/sms/settings/whatsapp-sandbox)

2. In the **"When a message comes in"** field, enter:
   ```
   https://distant-vaughn-noninitially.ngrok-free.dev/webhook/twilio
   ```

3. Set the HTTP method to: **POST**

4. Click **Save**

### Step 2: Join the WhatsApp Sandbox

1. Go to [WhatsApp Sandbox](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn)

2. You'll see a message like:
   ```
   join <code>
   ```

3. Send this message to your Twilio WhatsApp number: **+1 209-806-4977**

4. You should receive a confirmation message

### Step 3: Test the Agent

Send a message to **+1 209-806-4977** via WhatsApp:

**Example messages to try:**
- "Hello, what do you do?"
- "What services do you offer?"
- "How much does ERP implementation cost?"
- "I want to book a consultation"

The AI agent should respond automatically with information about Workmerate ERP Solutions.

## 🔍 Monitoring

### Check Server Logs
The uvicorn server (running in your terminal) will show:
- Incoming webhook requests
- AI agent processing
- Outgoing message responses

### Check Ngrok Dashboard
Visit: `http://127.0.0.1:4040`
- See all HTTP requests in real-time
- Inspect request/response details
- Debug webhook issues

## ⚠️ Important Notes

### Phone Number Format
When testing programmatically, use the full international format:
- ✅ Correct: `whatsapp:+2347012345678` (with country code)
- ❌ Wrong: `whatsapp:347012345678` (missing +)

### Ngrok Session
- The ngrok URL changes each time you restart ngrok (unless you have a paid plan)
- If you restart ngrok, you'll need to update the webhook URL in Twilio Console

### OpenAI API
- Make sure your OpenAI API key has sufficient credits
- The agent uses GPT-4o-mini model for responses

## 🚀 Production Deployment

For production use, you should:

1. **Deploy to a cloud platform**:
   - Render
   - Railway
   - DigitalOcean
   - Heroku

2. **Get a permanent domain** instead of ngrok

3. **Request Twilio WhatsApp Business API access** for your own WhatsApp number

4. **Set up proper monitoring and logging**

## 📊 API Endpoints

| Endpoint | URL |
|----------|-----|
| API Info | https://distant-vaughn-noninitially.ngrok-free.dev/ |
| Health Check | https://distant-vaughn-noninitially.ngrok-free.dev/health |
| Webhook | https://distant-vaughn-noninitially.ngrok-free.dev/webhook/twilio |
| API Docs | https://distant-vaughn-noninitially.ngrok-free.dev/docs |

## 🎯 Next Steps

1. ✅ Configure the webhook URL in Twilio Console (see Step 1 above)
2. ✅ Join the WhatsApp Sandbox (see Step 2 above)
3. ✅ Send a test message (see Step 3 above)
4. 📝 Customize the knowledge base in `app/agent/knowledge.py`
5. 🎨 Adjust the AI behavior in `app/agent/core.py`

---

**Need Help?** Check the logs in your terminal or visit the ngrok dashboard at http://127.0.0.1:4040
