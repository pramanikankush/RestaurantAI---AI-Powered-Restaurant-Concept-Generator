import os
import json
from datetime import datetime
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain

load_dotenv()

def get_llm():
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.1-8b-instant"
    )

def generate_restaurant_concept(cuisine, budget_range="medium", dietary_restrictions=None, location_type="urban"):
    llm = get_llm()
    
    # Enhanced restaurant name prompt
    name_prompt = PromptTemplate(
        input_variables=['cuisine', 'location_type'],
        template="""Generate ONE authentic restaurant name for {cuisine} cuisine in a {location_type} location.
        
        Requirements:
        - Culturally authentic to {cuisine} cuisine
        - Memorable and pronounceable
        - Suitable for {location_type} setting
        
        Return ONLY the restaurant name.
        
        Restaurant name:"""
    )
    
    # Menu items with dietary considerations
    dietary_filter = f" (include {dietary_restrictions} options)" if dietary_restrictions else ""
    menu_prompt = PromptTemplate(
        input_variables=['cuisine', 'restaurant_name', 'budget_range'],
        template=f"""Create 5 authentic {{cuisine}} dishes for "{{restaurant_name}}" with {{budget_range}} pricing{dietary_filter}.
        
        Include: 1 appetizer, 3 main courses, 1 dessert
        
        Return ONLY dish names separated by commas.
        
        Menu items:"""
    )
    
    # Business concept prompt
    concept_prompt = PromptTemplate(
        input_variables=['cuisine', 'restaurant_name', 'location_type'],
        template="""Create a restaurant concept description for "{restaurant_name}" - a {cuisine} restaurant in {location_type} area.
        
        Include: ambiance, target audience, unique selling point (2-3 sentences max)
        
        Concept:"""
    )
    
    # Pricing prompt
    pricing_prompt = PromptTemplate(
        input_variables=['menu_items', 'budget_range'],
        template="""Estimate prices for these menu items: {menu_items}
        
        Budget range: {budget_range}
        
        Return format: Item1: $X, Item2: $Y (separated by commas)
        
        Prices:"""
    )
    
    # Marketing tagline prompt
    tagline_prompt = PromptTemplate(
        input_variables=['restaurant_name', 'cuisine'],
        template="""Create a catchy marketing tagline for "{restaurant_name}" - a {cuisine} restaurant.
        
        Requirements: memorable, 3-7 words, captures essence
        
        Tagline:"""
    )
    
    # Create chains
    name_chain = LLMChain(llm=llm, prompt=name_prompt, output_key="restaurant_name")
    menu_chain = LLMChain(llm=llm, prompt=menu_prompt, output_key="menu_items")
    concept_chain = LLMChain(llm=llm, prompt=concept_prompt, output_key="concept")
    pricing_chain = LLMChain(llm=llm, prompt=pricing_prompt, output_key="pricing")
    tagline_chain = LLMChain(llm=llm, prompt=tagline_prompt, output_key="tagline")
    
    # Sequential chain
    sequential_chain = SequentialChain(
        chains=[name_chain, menu_chain, concept_chain, pricing_chain, tagline_chain],
        input_variables=['cuisine', 'budget_range', 'location_type'],
        output_variables=['restaurant_name', 'menu_items', 'concept', 'pricing', 'tagline']
    )
    
    result = sequential_chain({
        'cuisine': cuisine,
        'budget_range': budget_range,
        'location_type': location_type
    })
    
    return {
        'restaurant_name': result['restaurant_name'].strip(),
        'menu_items': result['menu_items'].strip(),
        'concept': result['concept'].strip(),
        'pricing': result['pricing'].strip(),
        'tagline': result['tagline'].strip(),
        'generated_at': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

def save_restaurant_concept(concept_data, filename=None):
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"restaurant_concept_{timestamp}.json"
    
    os.makedirs("saved_concepts", exist_ok=True)
    filepath = os.path.join("saved_concepts", filename)
    
    with open(filepath, 'w') as f:
        json.dump(concept_data, f, indent=2)
    
    return filepath

def load_restaurant_concept(filename):
    filepath = os.path.join("saved_concepts", filename)
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return None

def get_saved_concepts():
    concepts_dir = "saved_concepts"
    if not os.path.exists(concepts_dir):
        return []
    
    files = [f for f in os.listdir(concepts_dir) if f.endswith('.json')]
    return sorted(files, reverse=True)

# Legacy function for backward compatibility
def generate_restaurant_name_and_items(cuisine):
    result = generate_restaurant_concept(cuisine)
    return {
        'restaurant_name': result['restaurant_name'],
        'menu_items': result['menu_items']
    }