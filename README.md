# 🤖 WhatsApp Customer Service Agent for Workmerate

An intelligent AI-powered WhatsApp customer service agent built with FastAPI, Twilio, and OpenAI. This system features a **Shadow Participant** admin dashboard that allows human agents to monitor, intervene, and take over conversations seamlessly.

## ✨ Key Features

### 🎯 AI-Powered Customer Service
- **Automated Responses**: AI agent handles customer inquiries about ERP solutions, pricing, and services
- **Context-Aware**: Maintains conversation history for personalized interactions
- **Knowledge Base**: Pre-configured with Workmerate ERP Solutions information
- **PDF Delivery**: Automatically sends pricing documents when requested

### 👥 Shadow Participant Dashboard
- **Real-Time Monitoring**: View all active conversations in a premium web interface
- **Human Intervention**: Take over conversations when needed
- **Approval Workflow**: Review and approve/edit bot responses before sending
- **Customer Query Visibility**: See exactly what customers asked before responding
- **Recent Questions Panel**: Quick summary of the last 3 customer questions in human mode
- **Enhanced Message Styling**: Visual indicators for customer messages (blue border + icons)

### 🔄 Conversation Management
- **Twilio Conversations API**: Proper conversation tracking with real SIDs
- **State Persistence**: Redis or in-memory storage for conversation states
- **Message History**: Complete chat history with proper sender classification
- **Bot Silencing**: Automatic bot silence when human agent takes over

## 🏗️ Architecture

```
┌─────────────────┐
│   WhatsApp      │ ← Customer sends message
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Twilio API     │ ← Forwards to webhook
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────────┐
│        FastAPI Application               │
│  ┌────────────────────────────────────┐ │
│  │  Webhook Handler                   │ │
│  │  • Receives WhatsApp messages      │ │
│  │  • Records in conversation state   │ │
│  │  • Triggers AI agent               │ │
│  └────────┬───────────────────────────┘ │
│           │                              │
│           ▼                              │
│  ┌────────────────────────────────────┐ │
│  │  AI Agent (OpenAI)                 │ │
│  │  • Processes customer query        │ │
│  │  • Generates response              │ │
│  │  • Stores as pending approval      │ │
│  └────────┬───────────────────────────┘ │
│           │                              │
│           ▼                              │
│  ┌────────────────────────────────────┐ │
│  │  Admin Dashboard                   │ │
│  │  • Human reviews response          │ │
│  │  • Sees customer query             │ │
│  │  • Approves/edits/rejects          │ │
│  │  • OR takes over conversation      │ │
│  └────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Twilio account with WhatsApp sandbox or approved number
- OpenAI-compatible API endpoint
- ngrok (for local development)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Babajidejoseph/whatsapp-customer-agent-for-Workmerate.git
cd whatsapp-customer-agent-for-Workmerate
```

2. **Create virtual environment**
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**
Create a `.env` file:
```env
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
TWILIO_CONVERSATIONS_SERVICE_SID=your_service_sid

# OpenAI Configuration
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_API_KEY=your_api_key

# Application Settings
APP_ENV=development
DEBUG=true
BASE_URL=https://your-ngrok-url.ngrok-free.app

# Optional: Redis for production
# REDIS_URL=redis://localhost:6379
```

5. **Run the application**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

6. **Expose with ngrok** (for local development)
```bash
ngrok http 8000
```

7. **Configure Twilio webhook**
- Go to your Twilio Console
- Set WhatsApp webhook URL to: `https://your-ngrok-url.ngrok-free.app/webhook/twilio`

## 📱 Usage

### For Customers
Simply send a WhatsApp message to your configured Twilio number. The AI agent will:
1. Receive and process your inquiry
2. Generate an intelligent response
3. Wait for admin approval (Shadow Participant mode)
4. Send the approved response back to you

### For Admins

#### Access the Dashboard
Navigate to `http://localhost:8000/admin/` to access the admin dashboard.

#### Review Pending Responses
1. Open the dashboard
2. Select a conversation from the list
3. View the pending bot response with:
   - **📨 Customer Query**: What the customer asked
   - **🤖 Bot's Proposed Response**: What the AI wants to send
4. Choose an action:
   - ✅ **Approve & Send**: Send the response as-is
   - ✏️ **Edit & Send**: Modify the response before sending
   - ❌ **Reject**: Don't send, wait for another customer message

#### Take Over a Conversation
1. Click **"Take Over"** button
2. Enter your email address for identification
3. You're now in **Human Mode**:
   - See the **Recent Customer Questions** panel at the top
   - Customer messages highlighted with blue border
   - Reply input becomes active
4. Send manual replies directly
5. Click **"Release to Bot"** when done

## 🎨 Dashboard Features

### Recent Customer Questions Panel
When in human mode, see the last 3 customer questions at a glance:
- Timestamps for each question
- Full question text
- Premium gradient design

### Enhanced Message Display
- 👤 **Customer** messages: Blue left border + light blue background
- 🤖 **Bot** messages: Standard styling
- 👨‍💼 **You** (Human): Standard styling

### Real-Time Stats
- Total Conversations
- Bot Handling (active)
- Human Handling (active)

## 📁 Project Structure

```
whatsapp-customer-agent/
├── app/
│   ├── admin/              # Admin dashboard routes
│   │   ├── routes.py       # API endpoints for dashboard
│   │   └── __init__.py
│   ├── agent/              # AI agent logic
│   │   ├── core.py         # Main agent implementation
│   │   ├── knowledge.py    # Knowledge base
│   │   └── __init__.py
│   ├── api/                # API routes
│   │   ├── webhook.py      # Twilio webhook handler
│   │   └── __init__.py
│   ├── conversations/      # Conversation management
│   │   ├── manager.py      # Conversation CRUD operations
│   │   ├── state.py        # State management
│   │   ├── client.py       # Twilio Conversations client
│   │   └── __init__.py
│   ├── twilio/             # Twilio integrations
│   │   ├── client.py       # Twilio client wrapper
│   │   └── __init__.py
│   ├── config.py           # Configuration management
│   └── main.py             # FastAPI application entry
├── static/
│   ├── admin/
│   │   └── dashboard.html  # Premium admin dashboard UI
│   └── Workmerate_ERP_Pricing.pdf
├── .env                    # Environment variables
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `TWILIO_ACCOUNT_SID` | Your Twilio Account SID | ✅ |
| `TWILIO_AUTH_TOKEN` | Your Twilio Auth Token | ✅ |
| `TWILIO_WHATSAPP_NUMBER` | WhatsApp number (format: `whatsapp:+14155238886`) | ✅ |
| `TWILIO_CONVERSATIONS_SERVICE_SID` | Conversations Service SID | ✅ |
| `OPENAI_API_KEY` | OpenAI API key or compatible endpoint key | ✅ |
| `OPENAI_BASE_URL` | OpenAI API base URL (default: `https://api.openai.com/v1`) | ❌ |
| `BASE_URL` | Your public ngrok/server URL | ✅ |
| `REDIS_URL` | Redis connection URL for production | ❌ |
| `APP_ENV` | Environment (`development` or `production`) | ❌ |
| `DEBUG` | Enable debug logging (`true` or `false`) | ❌ |

## 🛠️ Development

### Running Tests
```bash
pytest
```

### Code Style
```bash
# Format with black
black app/

# Lint with flake8
flake8 app/
```

### Hot Reload
The application supports hot reload during development:
```bash
uvicorn app.main:app --reload
```

## 🚢 Deployment

### Production Checklist
- [ ] Set `APP_ENV=production` in `.env`
- [ ] Configure Redis for state persistence
- [ ] Use a proper domain (not ngrok)
- [ ] Set up SSL/TLS certificates
- [ ] Configure proper authentication for admin dashboard
- [ ] Set up monitoring and logging
- [ ] Configure firewall rules
- [ ] Enable CORS appropriately

### Recommended Hosting
- **Application**: Railway, Render, or AWS EC2
- **Redis**: Redis Cloud or AWS ElastiCache
- **Static Files**: AWS S3 or Cloudflare

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'feat: Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Twilio** - WhatsApp Business API and Conversations API
- **OpenAI** - AI language model
- **FastAPI** - Modern Python web framework
- **Workmerate** - ERP Solutions provider

## 📞 Support

For issues, questions, or contributions:
- **Email**: admin@workmerate.com
- **GitHub Issues**: [Open an issue](https://github.com/Babajidejoseph/whatsapp-customer-agent-for-Workmerate/issues)

---

**Built with ❤️ for Workmerate ERP Solutions**
