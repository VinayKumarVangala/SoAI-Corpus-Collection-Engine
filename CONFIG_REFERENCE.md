# 🔧 Configuration Reference Guide

## 📋 Overview

This document shows where each environment variable is used in the Corpus Collection Engine codebase.

## 🗂️ File Locations

### Configuration Files
- **`template.env`** - Complete environment variables template
- **`app/utils/config.py`** - Configuration management class
- **`ENV_SETUP.md`** - Setup guide for environment variables
- **`.gitignore`** - Ensures `.env` files are not committed

### Code References

## 🔧 Database Configuration

### `DATABASE_PATH`
- **Default**: `"data/corpus.db"`
- **Used in**: `app/utils/database.py` (line 12)
- **Purpose**: SQLite database file path
- **Example**: `DATABASE_PATH="data/corpus.db"`

### `JSON_FALLBACK_PATH`
- **Default**: `"data/contributions.json"`
- **Used in**: `app/utils/database.py` (line 12)
- **Purpose**: JSON fallback storage file path
- **Example**: `JSON_FALLBACK_PATH="data/contributions.json"`

## 📁 File Upload Configuration

### `UPLOAD_DIR`
- **Default**: `"data/uploads"`
- **Used in**: `app/utils/file_utils.py` (line 13)
- **Purpose**: Directory for uploaded images
- **Example**: `UPLOAD_DIR="data/uploads"`

### `MAX_FILE_SIZE`
- **Default**: `10485760` (10MB)
- **Used in**: `app/utils/file_utils.py` (line 13)
- **Purpose**: Maximum file size for uploads
- **Example**: `MAX_FILE_SIZE=10485760`

### `ALLOWED_EXTENSIONS`
- **Default**: `".png,.jpg,.jpeg,.gif,.bmp,.webp"`
- **Used in**: `app/utils/file_utils.py` (line 15)
- **Purpose**: Allowed file extensions for uploads
- **Example**: `ALLOWED_EXTENSIONS=".png,.jpg,.jpeg,.gif,.bmp,.webp"`

### `IMAGE_MAX_WIDTH`
- **Default**: `1920`
- **Used in**: `app/utils/file_utils.py` (line 95)
- **Purpose**: Maximum image width for optimization
- **Example**: `IMAGE_MAX_WIDTH=1920`

### `IMAGE_MAX_HEIGHT`
- **Default**: `1080`
- **Used in**: `app/utils/file_utils.py` (line 95)
- **Purpose**: Maximum image height for optimization
- **Example**: `IMAGE_MAX_HEIGHT=1080`

### `IMAGE_QUALITY`
- **Default**: `85`
- **Used in**: `app/utils/file_utils.py` (line 98)
- **Purpose**: JPEG quality for image optimization
- **Example**: `IMAGE_QUALITY=85`

### `IMAGE_OPTIMIZE`
- **Default**: `true`
- **Used in**: `app/utils/file_utils.py` (line 98)
- **Purpose**: Enable/disable image optimization
- **Example**: `IMAGE_OPTIMIZE=true`

## 🤖 AI Model Configuration

### `ENABLE_AI_MODELS`
- **Default**: `true`
- **Used in**: `app/utils/ai_processor.py` (line 25)
- **Purpose**: Enable AI model loading
- **Example**: `ENABLE_AI_MODELS=true`

### `SKIP_AI_MODELS`
- **Default**: `false`
- **Used in**: `app/utils/ai_processor.py` (line 25)
- **Purpose**: Skip AI models for faster startup
- **Example**: `SKIP_AI_MODELS=false`

### `HUGGINGFACE_TOKEN`
- **Default**: `""`
- **Used in**: `app/utils/ai_processor.py` (future implementation)
- **Purpose**: Hugging Face API token for private models
- **Example**: `HUGGINGFACE_TOKEN="your-token-here"`

### `LANGUAGE_DETECTION_MODEL`
- **Default**: `"papluca/xlm-roberta-base-language-detection"`
- **Used in**: `app/utils/ai_processor.py` (line 35)
- **Purpose**: Model for language detection
- **Example**: `LANGUAGE_DETECTION_MODEL="papluca/xlm-roberta-base-language-detection"`

### `SENTIMENT_ANALYSIS_MODEL`
- **Default**: `"cardiffnlp/twitter-roberta-base-sentiment-latest"`
- **Used in**: `app/utils/ai_processor.py` (line 41)
- **Purpose**: Model for sentiment analysis
- **Example**: `SENTIMENT_ANALYSIS_MODEL="cardiffnlp/twitter-roberta-base-sentiment-latest"`

### `TEXT_CLASSIFICATION_MODEL`
- **Default**: `"facebook/bart-large-mnli"`
- **Used in**: `app/utils/ai_processor.py` (line 47)
- **Purpose**: Model for text classification
- **Example**: `TEXT_CLASSIFICATION_MODEL="facebook/bart-large-mnli"`

## 🌐 Server Configuration

### `STREAMLIT_SERVER_PORT`
- **Default**: `8501`
- **Used in**: Streamlit configuration
- **Purpose**: Server port number
- **Example**: `STREAMLIT_SERVER_PORT=8501`

### `STREAMLIT_SERVER_ADDRESS`
- **Default**: `"localhost"`
- **Used in**: Streamlit configuration
- **Purpose**: Server address
- **Example**: `STREAMLIT_SERVER_ADDRESS="localhost"`

### `STREAMLIT_SERVER_HEADLESS`
- **Default**: `false`
- **Used in**: Streamlit configuration
- **Purpose**: Run in headless mode
- **Example**: `STREAMLIT_SERVER_HEADLESS=false`

## 🔒 Security Configuration

### `SECRET_KEY`
- **Default**: `"your-secret-key-here-change-this-in-production"`
- **Used in**: Security features (future implementation)
- **Purpose**: Secret key for security features
- **Example**: `SECRET_KEY="your-very-secure-production-key"`

### `ENABLE_CSRF_PROTECTION`
- **Default**: `true`
- **Used in**: Security features (future implementation)
- **Purpose**: Enable CSRF protection
- **Example**: `ENABLE_CSRF_PROTECTION=true`

### `SESSION_TIMEOUT`
- **Default**: `3600`
- **Used in**: Session management (future implementation)
- **Purpose**: Session timeout in seconds
- **Example**: `SESSION_TIMEOUT=3600`

## 📊 Logging Configuration

### `LOG_LEVEL`
- **Default**: `"INFO"`
- **Used in**: `app/utils/config.py` (line 25)
- **Purpose**: Logging level
- **Example**: `LOG_LEVEL="INFO"`

### `LOG_FILE`
- **Default**: `"logs/app.log"`
- **Used in**: `app/utils/config.py` (line 25)
- **Purpose**: Log file path
- **Example**: `LOG_FILE="logs/app.log"`

### `LOG_FORMAT`
- **Default**: `"%(asctime)s - %(name)s - %(levelname)s - %(message)s"`
- **Used in**: `app/utils/config.py` (line 25)
- **Purpose**: Log message format
- **Example**: `LOG_FORMAT="%(asctime)s - %(name)s - %(levelname)s - %(message)s"`

## 🌍 Localization Configuration

### `DEFAULT_LANGUAGE`
- **Default**: `"en"`
- **Used in**: `app/utils/language_utils.py` (line 15)
- **Purpose**: Default application language
- **Example**: `DEFAULT_LANGUAGE="en"`

### `SUPPORTED_LANGUAGES`
- **Default**: `"en,hi,te,ta,bn,mr,gu,kn,ml,pa"`
- **Used in**: `app/utils/language_utils.py` (line 15)
- **Purpose**: List of supported languages
- **Example**: `SUPPORTED_LANGUAGES="en,hi,te,ta,bn,mr,gu,kn,ml,pa"`

### `ENABLE_AUTO_LANGUAGE_DETECTION`
- **Default**: `true`
- **Used in**: `app/utils/ai_processor.py` (line 75)
- **Purpose**: Enable automatic language detection
- **Example**: `ENABLE_AUTO_LANGUAGE_DETECTION=true`

## 🚀 Feature Flags

### `ENABLE_TRANSLATION`
- **Default**: `false`
- **Used in**: `app/utils/ai_processor.py` (line 375)
- **Purpose**: Enable translation features
- **Example**: `ENABLE_TRANSLATION=false`

### `ENABLE_SUMMARIZATION`
- **Default**: `false`
- **Used in**: `app/utils/ai_processor.py` (line 385)
- **Purpose**: Enable text summarization
- **Example**: `ENABLE_SUMMARIZATION=false`

### `ENABLE_EXPORT_FEATURES`
- **Default**: `true`
- **Used in**: Export functionality (future implementation)
- **Purpose**: Enable data export features
- **Example**: `ENABLE_EXPORT_FEATURES=true`

### `ENABLE_BACKUP_FEATURES`
- **Default**: `true`
- **Used in**: Backup functionality (future implementation)
- **Purpose**: Enable backup features
- **Example**: `ENABLE_BACKUP_FEATURES=true`

## 🏭 Application Configuration

### `APP_NAME`
- **Default**: `"Corpus Collection Engine"`
- **Used in**: Application branding
- **Purpose**: Application name
- **Example**: `APP_NAME="Corpus Collection Engine"`

### `APP_VERSION`
- **Default**: `"1.0.0"`
- **Used in**: Version information
- **Purpose**: Application version
- **Example**: `APP_VERSION="1.0.0"`

### `APP_ENV`
- **Default**: `"development"`
- **Used in**: Environment detection
- **Purpose**: Application environment
- **Example**: `APP_ENV="development"`

### `DEBUG`
- **Default**: `true`
- **Used in**: Debug mode configuration
- **Purpose**: Enable debug mode
- **Example**: `DEBUG=true`

## 🔄 Performance Configuration

### `ENABLE_CACHING`
- **Default**: `true`
- **Used in**: Caching functionality (future implementation)
- **Purpose**: Enable caching
- **Example**: `ENABLE_CACHING=true`

### `CACHE_TTL`
- **Default**: `3600`
- **Used in**: Caching functionality (future implementation)
- **Purpose**: Cache time-to-live in seconds
- **Example**: `CACHE_TTL=3600`

### `CACHE_MAX_SIZE`
- **Default**: `1000`
- **Used in**: Caching functionality (future implementation)
- **Purpose**: Maximum cache size
- **Example**: `CACHE_MAX_SIZE=1000`

## 🛠️ Development Configuration

### `ENABLE_DEBUG_MODE`
- **Default**: `true`
- **Used in**: Debug features
- **Purpose**: Enable debug mode
- **Example**: `ENABLE_DEBUG_MODE=true`

### `ENABLE_TEST_DATA`
- **Default**: `false`
- **Used in**: Testing features
- **Purpose**: Enable test data generation
- **Example**: `ENABLE_TEST_DATA=false`

### `ENABLE_MOCK_SERVICES`
- **Default**: `false`
- **Used in**: Testing features
- **Purpose**: Enable mock services for testing
- **Example**: `ENABLE_MOCK_SERVICES=false`

## 📞 Contact Configuration

### `CONTACT_EMAIL`
- **Default**: `"contact@corpus-engine.org"`
- **Used in**: Contact information
- **Purpose**: Contact email address
- **Example**: `CONTACT_EMAIL="contact@corpus-engine.org"`

### `CONTACT_PHONE`
- **Default**: `""`
- **Used in**: Contact information
- **Purpose**: Contact phone number
- **Example**: `CONTACT_PHONE=""`

### `WEBSITE_URL`
- **Default**: `"https://github.com/your-username/corpus-collection-engine"`
- **Used in**: Website links
- **Purpose**: Website URL
- **Example**: `WEBSITE_URL="https://github.com/your-username/corpus-collection-engine"`

## 🎨 Customization Configuration

### `APP_TITLE`
- **Default**: `"Corpus Collection Engine"`
- **Used in**: Application title
- **Purpose**: Application title
- **Example**: `APP_TITLE="Corpus Collection Engine"`

### `APP_DESCRIPTION`
- **Default**: `"Preserve and share India's linguistic and cultural heritage"`
- **Used in**: Application description
- **Purpose**: Application description
- **Example**: `APP_DESCRIPTION="Preserve and share India's linguistic and cultural heritage"`

### `APP_ICON`
- **Default**: `"🌏"`
- **Used in**: Application icon
- **Purpose**: Application icon
- **Example**: `APP_ICON="🌏"`

### `PRIMARY_COLOR`
- **Default**: `"#FF6B6B"`
- **Used in**: UI theming
- **Purpose**: Primary color for UI
- **Example**: `PRIMARY_COLOR="#FF6B6B"`

### `SECONDARY_COLOR`
- **Default**: `"#4ECDC4"`
- **Used in**: UI theming
- **Purpose**: Secondary color for UI
- **Example**: `SECONDARY_COLOR="#4ECDC4"`

## 📋 Usage Examples

### Quick Start Configuration
```env
# Essential configuration for quick start
APP_ENV="development"
DEBUG=true
SKIP_AI_MODELS=true
ENABLE_AI_MODELS=false
```

### Production Configuration
```env
# Production-ready configuration
APP_ENV="production"
DEBUG=false
LOG_LEVEL="WARNING"
SECRET_KEY="your-very-secure-production-key"
ENABLE_CSRF_PROTECTION=true
```

### Development Configuration
```env
# Development configuration
APP_ENV="development"
DEBUG=true
LOG_LEVEL="DEBUG"
ENABLE_TEST_DATA=true
ENABLE_MOCK_SERVICES=true
```

## 🔍 Validation

The configuration system automatically validates settings and provides warnings for:

- Default secret keys
- Missing directories
- Conflicting AI model settings
- Invalid file paths

Use `config.validate_config()` to check for configuration issues.
