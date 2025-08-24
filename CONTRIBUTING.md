# 🤝 Contributing to Corpus Collection Engine

Thank you for your interest in contributing to the Corpus Collection Engine! This project aims to preserve and share India's rich linguistic and cultural heritage through AI-powered corpus collection.

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Code Style](#code-style)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Issue Reporting](#issue-reporting)
- [Feature Requests](#feature-requests)
- [Translation Contributions](#translation-contributions)

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic knowledge of Streamlit and Python

### Development Setup

1. **Fork the repository**
   ```bash
   git clone https://github.com/your-username/corpus-collection-engine.git
   cd corpus-collection-engine
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application locally**
   ```bash
   streamlit run app/app.py
   ```

## 💻 Development Guidelines

### Code Style

- Follow PEP 8 style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions small and focused
- Use type hints where appropriate

### File Structure

```
app/
├── app.py              # Main Streamlit application
├── utils/              # Utility modules
│   ├── database.py     # Database operations
│   ├── ai_processor.py # AI and NLP processing
│   ├── language_utils.py # Multilingual support
│   └── file_utils.py   # File handling
├── pages/              # Additional Streamlit pages (future)
└── data/               # Data storage (auto-created)

tests/                  # Unit tests
├── test_basic.py       # Basic functionality tests
└── test_database.py    # Database tests

docs/                   # Documentation
├── api.md             # API documentation
└── deployment.md      # Deployment guide
```

### Testing

Run tests before submitting changes:

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=app --cov-report=html
```

### Database Changes

When modifying database schema:

1. Update the `DatabaseManager` class in `app/utils/database.py`
2. Add migration logic if needed
3. Update tests in `tests/test_database.py`
4. Document changes in CHANGELOG.md

## 🔧 Submitting Changes

### Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write clean, well-documented code
   - Add tests for new functionality
   - Update documentation if needed

3. **Test your changes**
   ```bash
   pytest tests/
   streamlit run app/app.py  # Test the application
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add new feature description"
   ```

5. **Push and create a pull request**
   ```bash
   git push origin feature/your-feature-name
   ```

### Commit Message Format

Use conventional commit format:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions or changes
- `chore:` Maintenance tasks

Example: `feat: add Hindi language support`

## 🐛 Issue Reporting

### Before Reporting

1. Check existing issues to avoid duplicates
2. Try to reproduce the issue locally
3. Check the documentation

### Issue Template

Use this template when reporting issues:

```markdown
**Description**
Brief description of the issue

**Steps to Reproduce**
1. Go to '...'
2. Click on '...'
3. See error

**Expected Behavior**
What you expected to happen

**Actual Behavior**
What actually happened

**Environment**
- OS: [e.g., Windows 10, macOS, Ubuntu]
- Python Version: [e.g., 3.8.5]
- Streamlit Version: [e.g., 1.28.0]
- Browser: [e.g., Chrome, Firefox]

**Additional Information**
Screenshots, logs, or other relevant information
```

## 💡 Feature Requests

### Before Requesting

1. Check if the feature already exists
2. Consider if it aligns with project goals
3. Think about implementation complexity

### Feature Request Template

```markdown
**Feature Description**
Detailed description of the requested feature

**Use Case**
How this feature would be used

**Proposed Implementation**
Optional: Your ideas for implementation

**Benefits**
Why this feature would be valuable

**Alternative Solutions**
Other ways to achieve the same goal
```

## 🌐 Translation Contributions

### Adding New Languages

1. **Update language support**
   - Add language to `get_supported_languages()` in `app/utils/language_utils.py`
   - Include language code, display name, native name, and flag

2. **Add translations**
   - Add translation dictionary to `_load_translations()` method
   - Translate all UI text elements
   - Test with native speakers if possible

3. **Update content types**
   - Add multilingual labels for content types
   - Include native language names where appropriate

### Translation Guidelines

- Maintain consistent terminology
- Consider cultural context
- Keep translations concise and clear
- Test with native speakers
- Use proper Unicode encoding

## 📚 Documentation

### Code Documentation

- Add docstrings to all functions and classes
- Include parameter descriptions and return types
- Provide usage examples for complex functions

### User Documentation

- Update README.md for new features
- Add screenshots for UI changes
- Include step-by-step guides for complex features

## 🎯 Project Goals

### Current Focus Areas

1. **Multilingual Support**
   - Expand Indian language coverage
   - Improve translation quality
   - Add language detection

2. **AI Integration**
   - Enhance text analysis
   - Add content categorization
   - Implement language translation

3. **User Experience**
   - Improve mobile responsiveness
   - Optimize for low-bandwidth
   - Add offline capabilities

4. **Data Quality**
   - Implement content validation
   - Add duplicate detection
   - Improve data export features

## 🤝 Community Guidelines

### Code of Conduct

- Be respectful and inclusive
- Help newcomers
- Provide constructive feedback
- Follow project conventions

### Communication

- Use clear, concise language
- Be patient with questions
- Provide context for suggestions
- Acknowledge contributions

## 📞 Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and general discussion
- **Documentation**: Check README.md and docs/ folder
- **Community**: Join our community channels

## 🙏 Acknowledgments

Thank you to all contributors who help preserve India's linguistic and cultural heritage through this project!

---

**Happy Contributing! 🌏✨**
