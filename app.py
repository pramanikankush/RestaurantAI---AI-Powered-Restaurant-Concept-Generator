import streamlit as st
import langchain_helper
from datetime import datetime
import json
import re

# Page configuration
st.set_page_config(
    page_title="RestaurantAI - AI-Powered Restaurant Concept Generator",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Main header
st.title("🍽️ RestaurantAI")
st.markdown("**AI-Powered Restaurant Concept Generator**")

# Sidebar
st.sidebar.header("🎯 Restaurant Configuration")

# Basic inputs
cuisine = st.sidebar.selectbox(
    "Select Cuisine Type",
    ['Indian', 'Italian', 'Mexican', 'American', 'Arabic', 'Chinese', 'Japanese', 'French', 'Thai', 'Mediterranean']
)

budget_range = st.sidebar.selectbox(
    "Budget Range",
    ['budget', 'medium', 'premium', 'luxury']
)

location_type = st.sidebar.selectbox(
    "Location Type",
    ['urban', 'suburban', 'downtown', 'beachfront', 'countryside']
)

dietary_restrictions = st.sidebar.multiselect(
    "Dietary Options",
    ['vegetarian', 'vegan', 'gluten-free', 'halal', 'kosher']
)

# Advanced options
with st.sidebar.expander("🔧 Advanced Options"):
    save_concept = st.checkbox("Save this concept")
    concept_name = st.text_input("Concept Name (optional)")

# Load saved concepts
st.sidebar.header("📁 Saved Concepts")
saved_concepts = langchain_helper.get_saved_concepts()
if saved_concepts:
    selected_concept = st.sidebar.selectbox("Load Saved Concept", ["None"] + saved_concepts)
    if selected_concept != "None" and st.sidebar.button("Load Concept"):
        loaded_data = langchain_helper.load_restaurant_concept(selected_concept)
        if loaded_data:
            st.session_state.loaded_concept = loaded_data

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    if st.button("🚀 Generate Restaurant Concept", type="primary", use_container_width=True):
        with st.spinner("Creating your restaurant concept..."):
            dietary_str = ", ".join(dietary_restrictions) if dietary_restrictions else None
            
            concept_data = langchain_helper.generate_restaurant_concept(
                cuisine=cuisine,
                budget_range=budget_range,
                dietary_restrictions=dietary_str,
                location_type=location_type
            )
            
            st.session_state.current_concept = concept_data
            
            if save_concept:
                filename = f"{concept_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json" if concept_name else None
                saved_path = langchain_helper.save_restaurant_concept(concept_data, filename)
                st.success(f"Concept saved to: {saved_path}")

# Display concept
if 'current_concept' in st.session_state or 'loaded_concept' in st.session_state:
    concept = st.session_state.get('current_concept') or st.session_state.get('loaded_concept')
    
    # Restaurant header
    st.header(f"🏪 {concept['restaurant_name']}")
    st.markdown(f"*\"{concept['tagline']}\"*")
    
    # Concept description
    st.subheader("🎨 Restaurant Concept")
    st.write(concept['concept'])
    
    # Menu and pricing
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📋 Signature Menu")
        menu_items = concept['menu_items'].split(', ')
        for item in menu_items:
            st.write(f"🍽️ {item}")
    
    with col2:
        st.subheader("💰 Estimated Pricing")
        # Extract prices using regex to handle garbled format
        pricing_text = concept['pricing']
        
        # Find all price patterns including ranges like "Item: 25-32" or "Item: $25"
        price_pattern = r'([A-Za-z][^:$]*?)\s*[:\s]+\s*\$?(\d+)(?:[\s\-−]+(\d+))?'
        matches = re.findall(price_pattern, pricing_text)
        
        if matches:
            for match in matches:
                item, price1, price2 = match
                # Clean item name
                clean_item = re.sub(r'\s+', ' ', item.strip())
                clean_item = re.sub(r'\([^)]*\)', lambda m: m.group(0).replace(' ', ''), clean_item)
                
                # Format price (range or single)
                if price2:
                    price_str = f"${price1}-${price2}"
                else:
                    price_str = f"${price1}"
                
                st.write(f"• **{clean_item}**: {price_str}")
        else:
            # Fallback to original method if regex fails
            st.write(pricing_text)
    
    # Export options
    st.divider()
    st.subheader("📤 Export Options")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📄 Download as JSON"):
            st.download_button(
                label="Download JSON",
                data=json.dumps(concept, indent=2),
                file_name=f"{concept['restaurant_name'].replace(' ', '_')}_concept.json",
                mime="application/json"
            )
    
    with col2:
        if st.button("📋 Copy to Clipboard"):
            concept_text = f"""
Restaurant: {concept['restaurant_name']}
Tagline: {concept['tagline']}
Concept: {concept['concept']}
Menu: {concept['menu_items']}
Pricing: {concept['pricing']}
Generated: {concept['generated_at']}
            """
            st.code(concept_text)
    
    with col3:
        if st.button("🔄 Generate New Variation"):
            st.session_state.pop('current_concept', None)
            st.rerun()

# Footer
st.divider()
st.markdown("🤖 Powered by LangChain & Groq AI | Built with Streamlit")
st.markdown("Generate authentic restaurant concepts with AI-powered creativity")