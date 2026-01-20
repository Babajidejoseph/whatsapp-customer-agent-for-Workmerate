"""Generate Workmerate ERP Pricing PDF."""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime

def create_pricing_pdf():
    """Create a professional pricing PDF for Workmerate ERP Solutions."""
    
    filename = "Workmerate_ERP_Pricing.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4,
                           topMargin=0.5*inch, bottomMargin=0.5*inch)
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1a237e'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#1a237e'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    )
    
    # Header with Logo
    from reportlab.platypus import Image
    import os
    
    if os.path.exists("logo.png"):
        # Add logo - adjust width/height as needed while maintaining aspect ratio
        logo = Image("logo.png", width=2.5*inch, height=0.5*inch)
        logo.hAlign = 'CENTER'
        elements.append(logo)
        elements.append(Spacer(1, 0.2*inch))
    
    # Title
    title = Paragraph("Workmerate ERP Solutions", title_style)
    subtitle = Paragraph("Pricing Guide 2026", styles['Normal'])
    elements.append(title)
    elements.append(subtitle)
    elements.append(Spacer(1, 0.3*inch))
    
    # Company Info
    company_info = [
        ["Contact", "+234 800 WORKMERATE"],
        ["Email", "info@workmerate.com"],
        ["Website", "www.workmerate.com"]
    ]
    
    company_table = Table(company_info, colWidths=[2*inch, 4*inch])
    company_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#424242')),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    
    elements.append(company_table)
    elements.append(Spacer(1, 0.4*inch))
    
    # Pricing Packages Header
    packages_heading = Paragraph("ERP Implementation Packages", heading_style)
    elements.append(packages_heading)
    elements.append(Spacer(1, 0.2*inch))
    
    # Starter Package
    starter_data = [
        ['Starter Package', ''],
        ['Ideal For', 'Small businesses (1-20 employees)'],
        ['Price Range', '₦2,000,000 - ₦5,000,000'],
        ['', ''],
        ['Includes:', ''],
        ['•', 'Basic ERP modules (Finance, Inventory, Sales)'],
        ['•', 'Up to 10 users'],
        ['•', '3 months implementation'],
        ['•', 'Basic training'],
        ['•', '6 months support']
    ]
    
    starter_table = Table(starter_data, colWidths=[1*inch, 5*inch])
    starter_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e8eaf6')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#1a237e')),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    elements.append(starter_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Professional Package
    professional_data = [
        ['Professional Package', ''],
        ['Ideal For', 'Growing businesses (20-100 employees)'],
        ['Price Range', '₦5,000,000 - ₦15,000,000'],
        ['', ''],
        ['Includes:', ''],
        ['•', 'Full ERP suite'],
        ['•', 'Up to 50 users'],
        ['•', 'Custom integrations'],
        ['•', 'Comprehensive training'],
        ['•', '12 months premium support']
    ]
    
    professional_table = Table(professional_data, colWidths=[1*inch, 5*inch])
    professional_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#c5cae9')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#1a237e')),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    elements.append(professional_table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Enterprise Package
    enterprise_data = [
        ['Enterprise Package', ''],
        ['Ideal For', 'Large organizations (100+ employees)'],
        ['Price Range', '₦15,000,000+'],
        ['', ''],
        ['Includes:', ''],
        ['•', 'Full ERP suite with customizations'],
        ['•', 'Unlimited users'],
        ['•', 'Multi-location deployment'],
        ['•', 'Dedicated project manager'],
        ['•', '24/7 priority support'],
        ['•', 'Quarterly business reviews']
    ]
    
    enterprise_table = Table(enterprise_data, colWidths=[1*inch, 5*inch])
    enterprise_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#9fa8da')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#1a237e')),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    elements.append(enterprise_table)
    elements.append(Spacer(1, 0.4*inch))
    
    # Footer
    footer_text = Paragraph(
        "<i>All packages include requirements analysis, system configuration, data migration, and user training. "
        "For a customized quote based on your specific needs, please contact our sales team.</i>",
        styles['Normal']
    )
    elements.append(footer_text)
    elements.append(Spacer(1, 0.2*inch))
    
    # Contact CTA
    cta_style = ParagraphStyle(
        'CTA',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.HexColor('#1a237e'),
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        spaceAfter=10
    )
    
    cta = Paragraph("📞 Book a Free Consultation Today!", cta_style)
    cta2 = Paragraph("Call: +234 800 WORKMERATE | Email: sales@workmerate.com", styles['Normal'])
    
    elements.append(cta)
    elements.append(cta2)
    
    # Build PDF
    doc.build(elements)
    print(f"✅ PDF generated successfully: {filename}")
    return filename

if __name__ == "__main__":
    create_pricing_pdf()
