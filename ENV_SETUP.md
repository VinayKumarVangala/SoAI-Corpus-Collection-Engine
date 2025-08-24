# 🔧 Environment Variables Setup Guide

## 📋 Overview

The Corpus Collection Engine uses environment variables for configuration. This guide shows you how to set up the environment variables for different use cases.

## 🚀 Quick Start

### 1. Create `.env` File

Create a `.env` file in your project root:

```bash
# Copy the template
cp template.env .env

# Or create a minimal .env file
touch .env
```

### 2. Basic Configuration

Add these essential variables to your `.env` file:

```env
# Application Settings
APP_NAME="Corpus Collection Engine"
APP_ENV="development"
DEBUG=true
LOG_LEVEL="INFO"

# Server Configuration
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS="localhost"

# Database & Storage
DATABASE_PATH="data/corpus.db"
JSON_FALLBACK_PATH="data/contributions.json"
UPLOAD_DIR="data/uploads"
MAX_FILE_SIZE=10485760

# AI Models (set to false for faster startup)
ENABLE_AI_MODELS=true
SKIP_AI_MODELS=false

# Security
SECRET_KEY="your-secret-key-here-change-this-in-production"

# Features
ENABLE_TRANSLATION=false
ENABLE_SUMMARIZATION=false
ENABLE_EXPORT_FEATURES=true

# Languages
DEFAULT_LANGUAGE="en"
SUPPORTED_LANGUAGES="en,hi,te,ta,bn,mr,gu,kn,ml,pa"
```

## ⚡ Fast Startup Configuration

To start the application quickly without AI models:

```env
# Disable AI models for faster startup
SKIP_AI_MODELS=true
ENABLE_AI_MODELS=false
```

## 🔑 API Keys & External Services

### Hugging Face Token (Optional)

```env
# For private models or higher rate limits
HUGGINGFACE_TOKEN="your-huggingface-token"
```

### Future External Services

```env
# Translation Services (future implementation)
# GOOGLE_TRANSLATE_API_KEY=""
# AZURE_TRANSLATOR_KEY=""
# DEEPL_API_KEY=""

# Cloud Storage (future implementation)
# AWS_ACCESS_KEY_ID=""
# AWS_SECRET_ACCESS_KEY=""
# AWS_REGION="us-east-1"
# AWS_S3_BUCKET="corpus-uploads"
```

## 🏭 Production Configuration

For production deployment:

```env
# Environment
APP_ENV="production"
DEBUG=false
LOG_LEVEL="WARNING"

# Security
SECRET_KEY="your-very-secure-production-secret-key"
ENABLE_CSRF_PROTECTION=true

# Performance
ENABLE_CACHING=true
CACHE_TTL=3600

# Monitoring
ENABLE_HEALTH_CHECKS=true
```

## 🔧 Configuration Reference

### Database Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_PATH` | `data/corpus.db` | SQLite database path |
| `JSON_FALLBACK_PATH` | `data/contributions.json` | JSON fallback file path |

### File Upload Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `UPLOAD_DIR` | `data/uploads` | Upload directory |
| `MAX_FILE_SIZE` | `10485760` | Max file size in bytes (10MB) |
| `ALLOWED_EXTENSIONS` | `.png,.jpg,.jpeg,.gif,.bmp,.webp` | Allowed file extensions |

### AI Model Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `ENABLE_AI_MODELS` | `true` | Enable AI model loading |
| `SKIP_AI_MODELS` | `false` | Skip AI models for faster startup |
| `HUGGINGFACE_TOKEN` | `""` | Hugging Face API token |

### Server Configuration

| Variable | Default | Description |
|----------|---------|-------------|
| `STREAMLIT_SERVER_PORT` | `8501` | Server port |
| `STREAMLIT_SERVER_ADDRESS` | `localhost` | Server address |
| `STREAMLIT_SERVER_HEADLESS` | `false` | Run in headless mode |

## 🛠️ Usage in Code

The configuration is automatically loaded when you import the config:

```python
from app.utils.config import config

# Access configuration values
print(config.APP_NAME)
print(config.DATABASE_PATH)
print(config.ENABLE_AI_MODELS)

# Get configuration groups
db_config = config.get_database_config()
upload_config = config.get_file_upload_config()
ai_config = config.get_ai_model_config()

# Validate configuration
warnings = config.validate_config()
for warning in warnings:
    print(warning)
```

## 🔍 Configuration Validation

The application automatically validates your configuration and shows warnings for:

- Default secret keys
- Missing directories
- Conflicting AI model settings
- Invalid file paths

## 📁 File Structure

```
project-root/
├── .env                    # Your environment variables (not in git)
├── template.env           # Complete template with all options
├── app/
│   └── utils/
│       └── config.py      # Configuration management
└── ENV_SETUP.md          # This guide
```

## 🚨 Security Notes

1. **Never commit `.env` files** to version control
2. **Change default secret keys** in production
3. **Use strong passwords** for database connections
4. **Rotate API keys** regularly
5. **Use environment-specific** configurations

## 🔄 Environment-Specific Files

You can create environment-specific files:

```bash
.env.development    # Development settings
.env.staging        # Staging settings  
.env.production     # Production settings
```

Load them based on your `APP_ENV` variable.

## 📞 Troubleshooting

### Common Issues

1. **Configuration not loading**: Check if `.env` file exists in project root
2. **Permission errors**: Ensure directories have proper permissions
3. **AI models not loading**: Check `ENABLE_AI_MODELS` and `SKIP_AI_MODELS` settings
4. **Database errors**: Verify `DATABASE_PATH` and directory permissions

### Debug Configuration

```python
from app.utils.config import config

# Print all configuration
for attr in dir(config):
    if not attr.startswith('_'):
        print(f"{attr}: {getattr(config, attr)}")
```

## 📚 Additional Resources

- See `template.env` for complete configuration options
- Check `app/utils/config.py` for configuration management code
- Review `DEPLOYMENT.md` for deployment-specific settings
