from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
import os

def generate_restaurant_pdf(concept_data, filename=None):
    if not filename:
        restaurant_name = concept_data['restaurant_name'].replace(' ', '_')
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{restaurant_name}_business_plan_{timestamp}.pdf"
    
    # Create directory if it doesn't exist
    os.makedirs("generated_pdfs", exist_ok=True)
    filepath = os.path.join("generated_pdfs", filename)
    
    # Create PDF document
    doc = SimpleDocTemplate(filepath, pagesize=A4)
    story = []
    
    # Get styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        textColor=colors.darkblue,
        alignment=1  # Center alignment
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.darkred
    )
    
    # Title
    story.append(Paragraph(f"🍽️ {concept_data['restaurant_name']}", title_style))
    story.append(Paragraph(f'"{concept_data["tagline"]}"', styles['Heading3']))
    story.append(Spacer(1, 20))
    
    # Restaurant Concept
    story.append(Paragraph("Restaurant Concept", heading_style))
    story.append(Paragraph(concept_data['concept'], styles['Normal']))
    story.append(Spacer(1, 15))
    
    # Menu Items
    story.append(Paragraph("Signature Menu Items", heading_style))
    menu_items = concept_data['menu_items'].split(', ')
    for i, item in enumerate(menu_items, 1):
        story.append(Paragraph(f"{i}. {item}", styles['Normal']))
    story.append(Spacer(1, 15))
    
    # Pricing
    story.append(Paragraph("Estimated Pricing", heading_style))
    pricing_items = concept_data['pricing'].split(', ')
    pricing_data = []
    for price in pricing_items:
        if ':' in price:
            item, cost = price.split(':', 1)
            pricing_data.append([item.strip(), cost.strip()])
    
    if pricing_data:
        pricing_table = Table(pricing_data, colWidths=[3*inch, 1.5*inch])
        pricing_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(pricing_table)
    
    story.append(Spacer(1, 20))
    
    # Footer
    story.append(Paragraph(f"Generated on: {concept_data['generated_at']}", styles['Italic']))
    story.append(Paragraph("Powered by RestaurantAI", styles['Italic']))
    
    # Build PDF
    doc.build(story)
    return filepath

def create_business_summary(concept_data):
    """Create a comprehensive business summary"""
    menu_items = concept_data['menu_items'].split(', ')
    
    summary = f"""
RESTAURANT BUSINESS CONCEPT SUMMARY

Restaurant Name: {concept_data['restaurant_name']}
Tagline: {concept_data['tagline']}

CONCEPT OVERVIEW:
{concept_data['concept']}

MENU OFFERINGS:
"""
    
    for i, item in enumerate(menu_items, 1):
        summary += f"{i}. {item}\n"
    
    summary += f"""
PRICING STRATEGY:
{concept_data['pricing']}

GENERATED: {concept_data['generated_at']}
POWERED BY: RestaurantAI - AI-Powered Restaurant Concept Generator
"""
    
    return summary