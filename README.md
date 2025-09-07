# 🍽️ RestaurantAI - AI-Powered Restaurant Concept Generator

A comprehensive AI-powered application that generates complete restaurant business concepts using LangChain, Groq AI, and Streamlit. Perfect for entrepreneurs, food industry professionals, and anyone looking to explore restaurant business ideas.

## 🌟 Features

- **AI-Powered Restaurant Naming**: Generate authentic, culturally-appropriate restaurant names
- **Complete Menu Creation**: Create diverse, authentic menu items with pricing estimates
- **Business Concept Development**: Generate comprehensive restaurant concepts with target audience analysis
- **Marketing Taglines**: Create catchy, memorable marketing slogans
- **Multi-Cuisine Support**: 10+ cuisine types (Indian, Italian, Mexican, Chinese, etc.)
- **Budget Range Options**: Budget, Medium, Premium, and Luxury pricing tiers
- **Location-Based Customization**: Urban, Suburban, Downtown, Beachfront, Countryside
- **Dietary Restrictions**: Vegetarian, Vegan, Gluten-free, Halal, Kosher options
- **Save/Load Concepts**: Persistent storage for restaurant concepts
- **Export Options**: JSON and text export functionality

## 🚀 Quick Start

1. **Clone and setup**
```bash
git clone <repository-url>
cd langchain
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

2. **Configure API key**
Create `.env` file:
```
GROQ_API_KEY=your_groq_api_key_here
```

3. **Run the application**
```bash
streamlit run app.py
```

## 🎯 How to Use

1. Select cuisine type, budget range, and location from sidebar
2. Add dietary restrictions if needed
3. Click "Generate Restaurant Concept"
4. View complete restaurant business concept
5. Save or export your concept

## 🏗️ Project Structure

```
langchain/
├── app.py                 # Main Streamlit application
├── langchain_helper.py    # AI logic and chain processing
├── pdf_generator.py       # PDF generation (optional)
├── requirements.txt       # Dependencies
├── .env                   # API keys
└── saved_concepts/        # Saved restaurant concepts
```

## 🔧 Technical Stack

- **Frontend**: Streamlit
- **AI Framework**: LangChain with Sequential Chains
- **LLM**: Groq API (Llama-3.1-8b-instant)
- **Data Storage**: JSON files
- **Language**: Python

## 📊 Resume Highlights

**Technical Skills Demonstrated:**
- AI/ML Integration (LangChain, Groq API)
- Full-Stack Development (Python, Streamlit)
- Prompt Engineering
- Data Management (JSON persistence)
- Software Architecture (Modular design)

**Business Value:**
- Automated restaurant concept validation
- Pricing strategy development
- Brand development and marketing

## 🔮 Future Enhancements

- PDF business plan generation
- Image generation for logos
- Financial projections
- Multi-language support
- API integrations (Yelp, Google Places)

## 📄 License

MIT License

---

**Built with ❤️ using LangChain, Groq AI, and Streamlit**