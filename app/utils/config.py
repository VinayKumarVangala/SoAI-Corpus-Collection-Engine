"""
Configuration management for Corpus Collection Engine.
Loads environment variables and provides centralized configuration.
"""

import os
import logging
from typing import Optional, Dict, Any, List
from pathlib import Path

class Config:
    """Configuration manager for the application"""
    
    def __init__(self):
        """Initialize configuration from environment variables"""
        self._load_environment_variables()
        self._setup_logging()
    
    def _load_environment_variables(self):
        """Load all environment variables with defaults"""
        
        # Application Configuration
        self.APP_NAME = os.getenv('APP_NAME', 'Corpus Collection Engine')
        self.APP_VERSION = os.getenv('APP_VERSION', '1.0.0')
        self.APP_ENV = os.getenv('APP_ENV', 'development')
        self.DEBUG = os.getenv('DEBUG', 'true').lower() == 'true'
        self.LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
        
        # Server Configuration
        self.STREAMLIT_SERVER_PORT = int(os.getenv('STREAMLIT_SERVER_PORT', '8501'))
        self.STREAMLIT_SERVER_ADDRESS = os.getenv('STREAMLIT_SERVER_ADDRESS', 'localhost')
        self.STREAMLIT_SERVER_HEADLESS = os.getenv('STREAMLIT_SERVER_HEADLESS', 'false').lower() == 'true'
        self.STREAMLIT_SERVER_ENABLE_CORS = os.getenv('STREAMLIT_SERVER_ENABLE_CORS', 'false').lower() == 'true'
        self.STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION = os.getenv('STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION', 'true').lower() == 'true'
        self.STREAMLIT_SERVER_MAX_UPLOAD_SIZE = int(os.getenv('STREAMLIT_SERVER_MAX_UPLOAD_SIZE', '200'))
        
        # Database Configuration
        self.DATABASE_PATH = os.getenv('DATABASE_PATH', 'data/corpus.db')
        self.JSON_FALLBACK_PATH = os.getenv('JSON_FALLBACK_PATH', 'data/contributions.json')
        
        # File Upload Configuration
        self.UPLOAD_DIR = os.getenv('UPLOAD_DIR', 'data/uploads')
        self.MAX_FILE_SIZE = int(os.getenv('MAX_FILE_SIZE', '10485760'))  # 10MB
        self.ALLOWED_EXTENSIONS = os.getenv('ALLOWED_EXTENSIONS', '.png,.jpg,.jpeg,.gif,.bmp,.webp').split(',')
        
        # Image Processing
        self.IMAGE_MAX_WIDTH = int(os.getenv('IMAGE_MAX_WIDTH', '1920'))
        self.IMAGE_MAX_HEIGHT = int(os.getenv('IMAGE_MAX_HEIGHT', '1080'))
        self.IMAGE_QUALITY = int(os.getenv('IMAGE_QUALITY', '85'))
        self.IMAGE_OPTIMIZE = os.getenv('IMAGE_OPTIMIZE', 'true').lower() == 'true'
        
        # AI Model Configuration
        self.ENABLE_AI_MODELS = os.getenv('ENABLE_AI_MODELS', 'true').lower() == 'true'
        self.SKIP_AI_MODELS = os.getenv('SKIP_AI_MODELS', 'false').lower() == 'true'
        
        # Hugging Face Configuration
        self.HUGGINGFACE_CACHE_DIR = os.getenv('HUGGINGFACE_CACHE_DIR', '~/.cache/huggingface')
        self.HUGGINGFACE_OFFLINE = os.getenv('HUGGINGFACE_OFFLINE', 'false').lower() == 'true'
        self.HUGGINGFACE_TOKEN = os.getenv('HUGGINGFACE_TOKEN', '')
        
        # Model Selection
        self.LANGUAGE_DETECTION_MODEL = os.getenv('LANGUAGE_DETECTION_MODEL', 'papluca/xlm-roberta-base-language-detection')
        self.SENTIMENT_ANALYSIS_MODEL = os.getenv('SENTIMENT_ANALYSIS_MODEL', 'cardiffnlp/twitter-roberta-base-sentiment-latest')
        self.TEXT_CLASSIFICATION_MODEL = os.getenv('TEXT_CLASSIFICATION_MODEL', 'facebook/bart-large-mnli')
        
        # Security Configuration
        self.SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-here-change-this-in-production')
        self.ENABLE_CSRF_PROTECTION = os.getenv('ENABLE_CSRF_PROTECTION', 'true').lower() == 'true'
        self.SESSION_TIMEOUT = int(os.getenv('SESSION_TIMEOUT', '3600'))
        
        # Rate Limiting
        self.RATE_LIMIT_REQUESTS = int(os.getenv('RATE_LIMIT_REQUESTS', '100'))
        self.RATE_LIMIT_WINDOW = int(os.getenv('RATE_LIMIT_WINDOW', '3600'))
        
        # Logging Configuration
        self.LOG_FILE = os.getenv('LOG_FILE', 'logs/app.log')
        self.LOG_FORMAT = os.getenv('LOG_FORMAT', '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        self.LOG_MAX_SIZE = int(os.getenv('LOG_MAX_SIZE', '10485760'))
        self.LOG_BACKUP_COUNT = int(os.getenv('LOG_BACKUP_COUNT', '5'))
        
        # Deployment Configuration
        self.DEPLOYMENT_PLATFORM = os.getenv('DEPLOYMENT_PLATFORM', 'local')
        self.ENABLE_HEALTH_CHECKS = os.getenv('ENABLE_HEALTH_CHECKS', 'true').lower() == 'true'
        self.HEALTH_CHECK_INTERVAL = int(os.getenv('HEALTH_CHECK_INTERVAL', '300'))
        
        # Feature Flags
        self.ENABLE_TRANSLATION = os.getenv('ENABLE_TRANSLATION', 'false').lower() == 'true'
        self.ENABLE_SUMMARIZATION = os.getenv('ENABLE_SUMMARIZATION', 'false').lower() == 'true'
        self.ENABLE_ADVANCED_ANALYTICS = os.getenv('ENABLE_ADVANCED_ANALYTICS', 'false').lower() == 'true'
        self.ENABLE_USER_AUTHENTICATION = os.getenv('ENABLE_USER_AUTHENTICATION', 'false').lower() == 'true'
        self.ENABLE_ADMIN_PANEL = os.getenv('ENABLE_ADMIN_PANEL', 'false').lower() == 'true'
        self.ENABLE_EXPORT_FEATURES = os.getenv('ENABLE_EXPORT_FEATURES', 'true').lower() == 'true'
        self.ENABLE_BACKUP_FEATURES = os.getenv('ENABLE_BACKUP_FEATURES', 'true').lower() == 'true'
        
        # Localization
        self.DEFAULT_LANGUAGE = os.getenv('DEFAULT_LANGUAGE', 'en')
        self.SUPPORTED_LANGUAGES = os.getenv('SUPPORTED_LANGUAGES', 'en,hi,te,ta,bn,mr,gu,kn,ml,pa').split(',')
        self.ENABLE_AUTO_LANGUAGE_DETECTION = os.getenv('ENABLE_AUTO_LANGUAGE_DETECTION', 'true').lower() == 'true'
        
        # Performance Configuration
        self.ENABLE_CACHING = os.getenv('ENABLE_CACHING', 'true').lower() == 'true'
        self.CACHE_TTL = int(os.getenv('CACHE_TTL', '3600'))
        self.CACHE_MAX_SIZE = int(os.getenv('CACHE_MAX_SIZE', '1000'))
        
        # Backup & Maintenance
        self.ENABLE_AUTO_BACKUP = os.getenv('ENABLE_AUTO_BACKUP', 'true').lower() == 'true'
        self.BACKUP_INTERVAL = int(os.getenv('BACKUP_INTERVAL', '86400'))
        self.BACKUP_RETENTION_DAYS = int(os.getenv('BACKUP_RETENTION_DAYS', '30'))
        self.BACKUP_PATH = os.getenv('BACKUP_PATH', 'backups/')
        
        self.ENABLE_AUTO_CLEANUP = os.getenv('ENABLE_AUTO_CLEANUP', 'true').lower() == 'true'
        self.CLEANUP_INTERVAL = int(os.getenv('CLEANUP_INTERVAL', '604800'))
        self.MAX_FILE_AGE_DAYS = int(os.getenv('MAX_FILE_AGE_DAYS', '90'))
        
        # Development & Testing
        self.ENABLE_DEBUG_MODE = os.getenv('ENABLE_DEBUG_MODE', 'true').lower() == 'true'
        self.ENABLE_TEST_DATA = os.getenv('ENABLE_TEST_DATA', 'false').lower() == 'true'
        self.ENABLE_MOCK_SERVICES = os.getenv('ENABLE_MOCK_SERVICES', 'false').lower() == 'true'
        
        self.TEST_DATABASE_PATH = os.getenv('TEST_DATABASE_PATH', 'test_data/test_corpus.db')
        self.TEST_UPLOAD_DIR = os.getenv('TEST_UPLOAD_DIR', 'test_data/test_uploads')
        
        # Customization
        self.APP_TITLE = os.getenv('APP_TITLE', 'Corpus Collection Engine')
        self.APP_DESCRIPTION = os.getenv('APP_DESCRIPTION', 'Preserve and share India\'s linguistic and cultural heritage')
        self.APP_ICON = os.getenv('APP_ICON', '🌏')
        self.PRIMARY_COLOR = os.getenv('PRIMARY_COLOR', '#FF6B6B')
        self.SECONDARY_COLOR = os.getenv('SECONDARY_COLOR', '#4ECDC4')
        
        self.CONTACT_EMAIL = os.getenv('CONTACT_EMAIL', 'contact@corpus-engine.org')
        self.CONTACT_PHONE = os.getenv('CONTACT_PHONE', '')
        self.WEBSITE_URL = os.getenv('WEBSITE_URL', 'https://github.com/your-username/corpus-collection-engine')
        
        # Legal & Compliance
        self.PRIVACY_POLICY_URL = os.getenv('PRIVACY_POLICY_URL', '')
        self.TERMS_OF_SERVICE_URL = os.getenv('TERMS_OF_SERVICE_URL', '')
        self.GDPR_COMPLIANT = os.getenv('GDPR_COMPLIANT', 'true').lower() == 'true'
        self.DATA_RETENTION_DAYS = int(os.getenv('DATA_RETENTION_DAYS', '2555'))
    
    def _setup_logging(self):
        """Setup logging configuration"""
        # Ensure log directory exists
        log_file_path = Path(self.LOG_FILE)
        log_file_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Configure logging
        logging.basicConfig(
            level=getattr(logging, self.LOG_LEVEL),
            format=self.LOG_FORMAT,
            handlers=[
                logging.FileHandler(self.LOG_FILE),
                logging.StreamHandler()
            ]
        )
    
    def get_database_config(self) -> Dict[str, Any]:
        """Get database configuration"""
        return {
            'db_path': self.DATABASE_PATH,
            'json_fallback': self.JSON_FALLBACK_PATH
        }
    
    def get_file_upload_config(self) -> Dict[str, Any]:
        """Get file upload configuration"""
        return {
            'upload_dir': self.UPLOAD_DIR,
            'max_file_size': self.MAX_FILE_SIZE,
            'allowed_extensions': self.ALLOWED_EXTENSIONS,
            'image_max_width': self.IMAGE_MAX_WIDTH,
            'image_max_height': self.IMAGE_MAX_HEIGHT,
            'image_quality': self.IMAGE_QUALITY,
            'image_optimize': self.IMAGE_OPTIMIZE
        }
    
    def get_ai_model_config(self) -> Dict[str, Any]:
        """Get AI model configuration"""
        return {
            'enable_ai_models': self.ENABLE_AI_MODELS and not self.SKIP_AI_MODELS,
            'huggingface_cache_dir': self.HUGGINGFACE_CACHE_DIR,
            'huggingface_offline': self.HUGGINGFACE_OFFLINE,
            'huggingface_token': self.HUGGINGFACE_TOKEN,
            'language_detection_model': self.LANGUAGE_DETECTION_MODEL,
            'sentiment_analysis_model': self.SENTIMENT_ANALYSIS_MODEL,
            'text_classification_model': self.TEXT_CLASSIFICATION_MODEL
        }
    
    def get_security_config(self) -> Dict[str, Any]:
        """Get security configuration"""
        return {
            'secret_key': self.SECRET_KEY,
            'enable_csrf_protection': self.ENABLE_CSRF_PROTECTION,
            'session_timeout': self.SESSION_TIMEOUT,
            'rate_limit_requests': self.RATE_LIMIT_REQUESTS,
            'rate_limit_window': self.RATE_LIMIT_WINDOW
        }
    
    def get_feature_flags(self) -> Dict[str, bool]:
        """Get feature flags"""
        return {
            'enable_translation': self.ENABLE_TRANSLATION,
            'enable_summarization': self.ENABLE_SUMMARIZATION,
            'enable_advanced_analytics': self.ENABLE_ADVANCED_ANALYTICS,
            'enable_user_authentication': self.ENABLE_USER_AUTHENTICATION,
            'enable_admin_panel': self.ENABLE_ADMIN_PANEL,
            'enable_export_features': self.ENABLE_EXPORT_FEATURES,
            'enable_backup_features': self.ENABLE_BACKUP_FEATURES
        }
    
    def is_production(self) -> bool:
        """Check if running in production environment"""
        return self.APP_ENV.lower() == 'production'
    
    def is_development(self) -> bool:
        """Check if running in development environment"""
        return self.APP_ENV.lower() == 'development'
    
    def validate_config(self) -> List[str]:
        """Validate configuration and return list of warnings"""
        warnings = []
        
        # Check for default secret key
        if self.SECRET_KEY == 'your-secret-key-here-change-this-in-production':
            warnings.append("WARNING: Using default secret key. Change SECRET_KEY in production.")
        
        # Check for required directories
        required_dirs = [
            Path(self.DATABASE_PATH).parent,
            Path(self.JSON_FALLBACK_PATH).parent,
            Path(self.UPLOAD_DIR),
            Path(self.LOG_FILE).parent
        ]
        
        for dir_path in required_dirs:
            if not dir_path.exists():
                warnings.append(f"WARNING: Directory does not exist: {dir_path}")
        
        # Check AI model configuration
        if self.SKIP_AI_MODELS and self.ENABLE_AI_MODELS:
            warnings.append("WARNING: Both SKIP_AI_MODELS and ENABLE_AI_MODELS are set. AI models will be disabled.")
        
        return warnings

# Global configuration instance
config = Config()
