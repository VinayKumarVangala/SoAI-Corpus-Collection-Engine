# 🌏 Corpus Collection Engine (AI-Powered Streamlit Application)

An open-source, AI-powered Streamlit application built by Team-XX as part of the **Viswam.AI Open-Source Challenge**.  
Our mission: **Enable users to preserve and share India's rich linguistic and cultural heritage while contributing to a high-quality corpus dataset.**

---

## 🚀 Project Overview
This project delivers a **Minimum Viable Product (MVP)** in just **1 week**, tested in **Week 2**, and expanded through **user acquisition in Weeks 3–4**.  
The app is designed for **low-bandwidth accessibility**, multilingual support, and **offline-first considerations**.  

- **Problem:** Lack of culturally diverse datasets for AI to understand Indian languages, traditions, and culture.  
- **Solution:** A simple, engaging application where users contribute local stories, proverbs, recipes, or memes — generating valuable linguistic data.  
- **Impact:** Crowdsourced, community-driven corpus collection to strengthen open-source AI for India.  

---

## ✨ Features
- 🌐 **Multilingual UI** — Supports multiple Indian languages (English, Hindi, Telugu, Tamil, Bengali, Marathi, Gujarati, Kannada, Malayalam, Punjabi).  
- 📝 **Corpus Contribution** — Users submit text (e.g., proverbs, recipes, captions).  
- 🖼️ **Image + Text** — Optional image uploads with descriptions (landmarks, memes, etc.).  
- 🤖 **AI Integration** — Open-source NLP models for text processing & language handling.  
- 📶 **Low-Bandwidth Mode** — Optimized for rural/low-internet regions.  
- 💾 **Offline-First** — Local caching and lightweight storage (SQLite + JSON fallback).  
- 📊 **Contribution Metrics** — Real-time dashboard with statistics and analytics.  

---

## 🏗️ Technical Architecture
- **Frontend:** [Streamlit](https://streamlit.io/)  
- **Backend:** Python-based with modular architecture
- **Database:** SQLite with JSON fallback for offline-first functionality
- **AI Models:** Open-source NLP/translation models (Hugging Face)  
- **Deployment:** [Hugging Face Spaces](https://huggingface.co/spaces)  
- **Data Storage:** Lightweight (JSON/DB) → scalable for larger corpus collection  

---

## 📂 Repository Structure
```
├── app/                    # Streamlit application code
│   ├── app.py             # Main application file
│   ├── utils/             # Helper functions (AI, DB, etc.)
│   │   ├── database.py    # Database operations
│   │   ├── ai_processor.py # AI and NLP processing
│   │   ├── language_utils.py # Multilingual support
│   │   └── file_utils.py  # File handling
│   └── pages/             # Multi-page Streamlit setup (future)
├── data/                  # Collected user contributions (auto-created)
├── tests/                 # Unit & integration tests
├── requirements.txt       # Python dependencies
├── app.py                 # Root entry point for deployment
├── REPORT.md              # Detailed project report
├── CHANGELOG.md           # Iteration history
├── CONTRIBUTING.md        # Guidelines for contributors
├── DEPLOYMENT.md          # Deployment instructions
├── LICENSE                # Open-source license
└── README.md              # Project overview
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- Git
- Virtual environment (recommended)

### Quick Start

1. **Clone Repository**
   ```bash
   git clone https://github.com/your-username/corpus-collection-engine.git
   cd corpus-collection-engine
   ```

2. **Create Virtual Environment**
   ```bash
   # Create virtual environment
   python -m venv venv
   
   # Activate virtual environment
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Application**
   ```bash
   # Option 1: Run from app directory
   streamlit run app/app.py
   
   # Option 2: Run from root directory
   streamlit run app.py
   ```

5. **Access Application**
   Open your browser and go to `http://localhost:8501`

### Development Setup

For development and testing:

```bash
# Install development dependencies
pip install -r requirements.txt

# Run tests
pytest tests/

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

## 🚀 Deployment

### Hugging Face Spaces (Recommended)

1. Create a new Space on [Hugging Face Spaces](https://huggingface.co/spaces)
2. Choose "Streamlit" as the SDK
3. Upload your code or connect your GitHub repository
4. The application will automatically deploy

### Other Platforms

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed deployment instructions for:
- Heroku
- Docker
- Railway
- Local production

## 🧪 Testing

Run the test suite:

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage report
pytest tests/ --cov=app --cov-report=html
```

## 🤝 Contributing

We welcome contributions from the community! 

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Commit your changes (`git commit -m 'feat: add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guidelines
- Add docstrings to all functions and classes
- Write tests for new functionality
- Update documentation as needed
- Use conventional commit messages

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

## 📜 License

This project is released under the [MIT License](LICENSE).

## 🙌 Acknowledgements

- **Streamlit** - For the excellent web application framework
- **Hugging Face** - For open-source AI models and deployment platform
- **Swecha** - For the open-source community support
- **Viswam.AI** - For the Open-Source Challenge opportunity
- **Open Source Contributors** - For inspiration and best practices

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/your-username/corpus-collection-engine/issues)
- **Documentation**: [README.md](README.md), [DEPLOYMENT.md](DEPLOYMENT.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

## 🗺️ Roadmap

### Version 1.1 (Planned)
- Voice-to-text input for regional languages
- Advanced content recommendation system
- User authentication and profiles
- API endpoints for external integrations

### Version 1.2 (Future)
- Mobile app version
- Real-time collaboration features
- Advanced analytics and insights
- Machine learning model training

## ⚡ Built with ❤️ under 4 weeks by Team-XX for Viswam.AI's Open-Source Challenge

---

**🌏 Preserving India's Linguistic Heritage, One Contribution at a Time**
