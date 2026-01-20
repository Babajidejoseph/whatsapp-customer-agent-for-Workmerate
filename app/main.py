"""FastAPI application entry point for WhatsApp Customer Service Agent."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api.webhook import router as webhook_router
from app.config import get_settings
from app.admin.routes import router as admin_router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    settings = get_settings()
    logger.info(f"Starting WhatsApp Customer Service Agent ({settings.app_env})")
    logger.info("Twilio webhook ready to receive messages")
    logger.info("Admin interface available at /admin")
    
    yield
    
    # Shutdown
    logger.info("Shutting down WhatsApp Customer Service Agent")


# Create FastAPI application
app = FastAPI(
    title="WhatsApp Customer Service Agent",
    description="AI-powered WhatsApp customer service for Workmerate ERP Solutions",
    version="2.0.0",  # Bumped version for Conversations API
    lifespan=lifespan
)

# Mount static files - Use absolute path
import os
static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
if not os.path.exists(static_dir):
    os.makedirs(static_dir)

app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(webhook_router)
app.include_router(admin_router)


@app.get("/")
async def root():
    """Root endpoint with API information."""
    # Health check endpoint
    return {
        "service": "WhatsApp Customer Service Agent",
        "provider": "Workmerate ERP Solutions",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "webhook": "/webhook/twilio",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Application health check endpoint."""
    return {
        "status": "healthy",
        "service": "whatsapp-customer-agent"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
