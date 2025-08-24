"""
Utility modules for the Corpus Collection Engine.

This package contains utility classes for:
- Database management (SQLite + JSON fallback)
- AI processing and text analysis
- Language utilities and translations
- File handling and image processing
- Configuration management
"""

from .database import DatabaseManager
from .ai_processor import AIProcessor
from .language_utils import LanguageUtils
from .file_utils import FileUtils
from .config import config, Config

__all__ = [
    'DatabaseManager',
    'AIProcessor', 
    'LanguageUtils',
    'FileUtils',
    'config',
    'Config'
]

__version__ = '1.0.0'
