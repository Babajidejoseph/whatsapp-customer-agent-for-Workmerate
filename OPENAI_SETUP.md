# OpenAI API Key Setup Guide

## Issue

The WhatsApp agent is working correctly, but the OpenAI API key is invalid. This causes the agent to return an error message instead of generating AI responses.

## Solution

### Step 1: Get a Valid OpenAI API Key

1. Go to [OpenAI Platform API Keys](https://platform.openai.com/api-keys)
2. Sign in with your OpenAI account (or create one if you don't have it)
3. Click **"Create new secret key"**
4. Give it a name (e.g., "WhatsApp Agent")
5. Copy the key - it will start with `sk-proj-` or `sk-`
6. **Important:** Save it somewhere safe - you won't be able to see it again!

### Step 2: Add Credits to Your Account

1. Go to [OpenAI Billing](https://platform.openai.com/account/billing)
2. Add a payment method
3. Add credits (minimum $5 recommended)
4. The GPT-4o-mini model is very affordable: ~$0.15 per million tokens

### Step 3: Update Your `.env` File

Open `.env` and replace line 7:

**Current (invalid):**
```
OPENAI_API_KEY=sk-mhOCLLmm0o8AcVr-kkVp9g
```

**New (your actual key):**
```
OPENAI_API_KEY=sk-proj-your-actual-key-here
```

### Step 4: Test

1. Save the `.env` file
2. The server will automatically reload
3. Send a WhatsApp message to test
4. You should now get AI-generated responses!

## Verification

Once you've updated the key, you can verify it works by running:

```bash
python test_twilio.py
```

Or send a WhatsApp message to **+1 415-523-8886** and you should get an intelligent response about Workmerate ERP Solutions!
