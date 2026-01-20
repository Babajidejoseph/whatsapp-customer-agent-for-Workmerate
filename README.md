# WhatsApp Customer Service Agent

AI-powered customer service agent for **Workmerate ERP Solutions** using WhatsApp via Twilio API.

## Features

- 🤖 **AI-Powered Responses** - OpenAI GPT-4o-mini for intelligent conversations
- 📱 **WhatsApp Integration** - Twilio API for message handling
- 💼 **ERP Knowledge Base** - Comprehensive info about services, pricing, FAQs
- 🔄 **Conversation Memory** - Maintains context per customer
- ⚡ **Async Processing** - Fast webhook responses with background processing

## Project Structure

```
Whatsapp Customer Agent/
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── config.py            # Settings management
│   ├── twilio/
│   │   ├── client.py        # Twilio API client
│   │   └── models.py        # Data models
│   ├── agent/
│   │   ├── core.py          # AI agent logic
│   │   └── knowledge.py     # Business knowledge base
│   └── api/
│       └── webhook.py       # Webhook endpoint
├── .env.example
├── requirements.txt
├── test_twilio.py           # Test script for Twilio
└── README.md
```

## Setup

### 1. Create Virtual Environment

```bash
cd "Whatsapp Customer Agent"
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Copy `.env.example` to `.env` and fill in your credentials:

```bash
copy .env.example .env
```

Edit `.env`:
```env
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
OPENAI_API_KEY=your_openai_api_key
```

### 4. Run the Application

```bash
uvicorn app.main:app --reload --port 8000
```

## Twilio Configuration

### Get API Credentials

1. Sign up at [Twilio](https://www.twilio.com/try-twilio)
2. Go to Console → Account Info
3. Copy your **Account SID** and **Auth Token**

### WhatsApp Sandbox Setup (Development)

For testing, use Twilio's WhatsApp Sandbox:

1. Go to [Twilio Console → Messaging → Try it out → Send a WhatsApp message](https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn)
2. Follow the instructions to join the sandbox (send a code to the Twilio number)
3. Use the sandbox number as your `TWILIO_WHATSAPP_NUMBER` (e.g., `whatsapp:+14155238886`)

### Configure Webhook

1. In Twilio Console, go to Messaging → Settings → WhatsApp Sandbox Settings
2. Set "When a message comes in" to: `https://your-domain.com/webhook/twilio`
3. For local testing, use ngrok:

```bash
ngrok http 8000
```

Then use the ngrok URL (e.g., `https://abc123.ngrok.io/webhook/twilio`) as your webhook endpoint.

### Production WhatsApp Setup

For production, you need to:
1. Request access to Twilio's WhatsApp Business API
2. Get your WhatsApp number approved
3. Configure the production webhook URL

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/webhook/twilio` | POST | Twilio webhook receiver |
| `/docs` | GET | Swagger documentation |

## Testing

### Test Configuration

Run the test script to verify your Twilio setup:

```bash
python test_twilio.py
```

### Test via WhatsApp

1. Join the Twilio WhatsApp Sandbox (see setup above)
2. Send a message to the Twilio sandbox number
3. The agent should respond automatically

### Example Conversations

**Customer:** "Hello, what do you do?"  
**Agent:** "Hello! Welcome to Workmerate ERP Solutions. We're a leading ERP integrator helping businesses streamline operations..."

**Customer:** "How much does it cost?"  
**Agent:** "Our pricing depends on your business size and needs. Here's an overview: Starter Package (₦2-5M)..."

## Customization

### Modify Knowledge Base

Edit `app/agent/knowledge.py` to:
- Update company information
- Add/modify services
- Change pricing tiers
- Update FAQs

### Adjust AI Behavior

Edit `app/agent/core.py` to modify:
- System prompt
- Response length (max_tokens)
- Temperature (creativity level)

## Deployment

### Production Considerations

1. Use proper CORS settings in `app/main.py`
2. Set `DEBUG=false` in production
3. Use HTTPS for webhook endpoint
4. Consider rate limiting
5. Add logging/monitoring
6. Secure your Twilio credentials

### Deploy to Cloud

Recommended platforms:
- **Render** - Easy Python deployment
- **Railway** - Simple container deployment
- **DigitalOcean App Platform** - Scalable hosting
- **Heroku** - Quick deployment with add-ons

## License

MIT License - Workmerate ERP Solutions
