"""ERP Integrator business knowledge base for the AI agent."""

COMPANY_INFO = {
    "name": "Workmerate ERP Solutions",
    "tagline": "Your Trusted ERP Implementation Partner",
    "description": """
Workmerate ERP Solutions is a leading ERP integrator helping businesses streamline 
their operations through cutting-edge enterprise resource planning solutions. We 
specialize in implementing, customizing, and supporting ERP systems for small and 
medium enterprises across Nigeria and Africa.
    """.strip(),
    "founded": "2018",
    "headquarters": "Lagos, Nigeria",
    "phone": "+234 800 WORKMERATE",
    "email": "info@workmerate.com",
    "website": "https://www.workmerate.com",
    "working_hours": "Monday - Friday: 8:00 AM - 6:00 PM WAT"
}

SERVICES = {
    "erp_implementation": {
        "name": "ERP Implementation",
        "description": """
We implement industry-leading ERP systems tailored to your business needs:
• SAP Business One - Ideal for growing SMEs
• Oracle NetSuite - Cloud-first ERP solution
• Odoo - Flexible open-source ERP
• Microsoft Dynamics 365 - Integrated business applications
        """.strip(),
        "timeline": "8-16 weeks depending on complexity",
        "includes": [
            "Requirements analysis",
            "System configuration",
            "Data migration",
            "User training",
            "Go-live support"
        ]
    },
    "system_integration": {
        "name": "System Integration & Migration",
        "description": """
Seamlessly connect your existing systems and migrate legacy data:
• Legacy system migration
• Third-party integrations (CRM, E-commerce, Banking)
• API development
• Custom connectors
        """.strip(),
        "timeline": "4-12 weeks"
    },
    "custom_development": {
        "name": "Custom Module Development",
        "description": """
Extend your ERP with custom modules designed for your unique processes:
• Custom reports and dashboards
• Workflow automation
• Industry-specific modules
• Mobile applications
        """.strip(),
        "timeline": "2-8 weeks per module"
    },
    "training_support": {
        "name": "Training & Support",
        "description": """
Comprehensive training and ongoing support services:
• End-user training
• Administrator training
• 24/7 helpdesk support
• Regular system health checks
• Performance optimization
        """.strip(),
        "support_levels": ["Basic", "Standard", "Premium"]
    },
    "cloud_solutions": {
        "name": "Cloud ERP Solutions",
        "description": """
Move your ERP to the cloud for flexibility and scalability:
• Cloud migration services
• Hybrid deployment options
• AWS, Azure, and Google Cloud hosting
• Disaster recovery setup
        """.strip()
    }
}

INDUSTRIES = [
    "Manufacturing",
    "Retail & Distribution",
    "Healthcare",
    "Financial Services",
    "Construction & Real Estate",
    "Professional Services",
    "E-commerce",
    "Logistics & Transportation"
]

PRICING_TIERS = {
    "starter": {
        "name": "Starter Package",
        "ideal_for": "Small businesses (1-20 employees)",
        "price_range": "₦2,000,000 - ₦5,000,000",
        "includes": [
            "Basic ERP modules (Finance, Inventory, Sales)",
            "Up to 10 users",
            "3 months implementation",
            "Basic training",
            "6 months support"
        ]
    },
    "professional": {
        "name": "Professional Package",
        "ideal_for": "Growing businesses (20-100 employees)",
        "price_range": "₦5,000,000 - ₦15,000,000",
        "includes": [
            "Full ERP suite",
            "Up to 50 users",
            "Custom integrations",
            "Comprehensive training",
            "12 months premium support"
        ]
    },
    "enterprise": {
        "name": "Enterprise Package",
        "ideal_for": "Large organizations (100+ employees)",
        "price_range": "₦15,000,000+",
        "includes": [
            "Full ERP suite with customizations",
            "Unlimited users",
            "Multi-location deployment",
            "Dedicated project manager",
            "24/7 priority support",
            "Quarterly business reviews"
        ]
    }
}

FAQ = {
    "implementation_time": {
        "question": "How long does ERP implementation take?",
        "answer": """
Implementation typically takes 8-16 weeks depending on:
• Business complexity
• Number of modules
• Data migration requirements
• Customization needs

We follow an agile approach with phased rollouts to minimize disruption.
        """.strip()
    },
    "roi": {
        "question": "What ROI can I expect from ERP?",
        "answer": """
Our clients typically see:
• 20-30% improvement in operational efficiency
• 15-25% reduction in inventory costs
• 40% faster financial close
• Significant reduction in manual errors

ROI is usually realized within 12-18 months of go-live.
        """.strip()
    },
    "support": {
        "question": "What support do you provide after implementation?",
        "answer": """
We offer comprehensive post-implementation support:
• 24/7 helpdesk for critical issues
• Regular system updates and patches
• Performance monitoring
• User refresher training
• Quarterly system health checks
        """.strip()
    },
    "consultation": {
        "question": "How can I book a consultation?",
        "answer": """
You can book a free consultation in several ways:
• Reply with "BOOK CONSULTATION" and we'll arrange a call
• Call us at +234 800 WORKMERATE
• Email: sales@workmerate.com
• Visit: https://www.workmerate.com/book-demo

Our consultants typically respond within 2 business hours.
        """.strip()
    }
}


def get_full_knowledge_base() -> str:
    """Generate the complete knowledge base as a formatted string."""
    kb = []
    
    # Company Info
    kb.append("=== COMPANY INFORMATION ===")
    kb.append(f"Company: {COMPANY_INFO['name']}")
    kb.append(f"Tagline: {COMPANY_INFO['tagline']}")
    kb.append(f"About: {COMPANY_INFO['description']}")
    kb.append(f"Contact: {COMPANY_INFO['phone']} | {COMPANY_INFO['email']}")
    kb.append(f"Hours: {COMPANY_INFO['working_hours']}")
    kb.append("")
    
    # Services
    kb.append("=== OUR SERVICES ===")
    for key, service in SERVICES.items():
        kb.append(f"\n{service['name']}:")
        kb.append(service['description'])
        if 'timeline' in service:
            kb.append(f"Timeline: {service['timeline']}")
    kb.append("")
    
    # Industries
    kb.append("=== INDUSTRIES WE SERVE ===")
    kb.append(", ".join(INDUSTRIES))
    kb.append("")
    
    # Pricing
    kb.append("=== PRICING PACKAGES ===")
    for key, tier in PRICING_TIERS.items():
        kb.append(f"\n{tier['name']} ({tier['ideal_for']}):")
        kb.append(f"Price Range: {tier['price_range']}")
        kb.append("Includes: " + ", ".join(tier['includes'][:3]) + "...")
    kb.append("")
    
    # FAQ
    kb.append("=== FREQUENTLY ASKED QUESTIONS ===")
    for key, faq in FAQ.items():
        kb.append(f"\nQ: {faq['question']}")
        kb.append(f"A: {faq['answer']}")
    
    return "\n".join(kb)
