import pytest
import os
import tempfile
from app.utils.database import DatabaseManager
from app.utils.language_utils import LanguageUtils
from app.utils.ai_processor import AIProcessor
from app.utils.file_utils import FileUtils

def test_database_manager_init():
    """Test database manager initialization"""
    with tempfile.TemporaryDirectory() as temp_dir:
        db_path = os.path.join(temp_dir, "test.db")
        json_path = os.path.join(temp_dir, "test.json")
        db_manager = DatabaseManager(db_path, json_path)
        assert db_manager is not None

def test_language_utils():
    """Test language utilities"""
    lang_utils = LanguageUtils()
    languages = lang_utils.get_supported_languages()
    assert len(languages) > 0
    assert any(lang['code'] == 'en' for lang in languages)
    assert any(lang['code'] == 'hi' for lang in languages)

def test_ai_processor_init():
    """Test AI processor initialization"""
    ai_processor = AIProcessor()
    assert ai_processor is not None

def test_file_utils_init():
    """Test file utilities initialization"""
    with tempfile.TemporaryDirectory() as temp_dir:
        upload_dir = os.path.join(temp_dir, "uploads")
        file_utils = FileUtils(upload_dir)
        assert file_utils is not None
        assert os.path.exists(upload_dir)

def test_language_translation():
    """Test language translation functionality"""
    lang_utils = LanguageUtils()
    lang_utils.set_current_language('en')
    assert lang_utils.get_text('welcome_title') == '🌏 Welcome to Corpus Collection Engine'
    
    lang_utils.set_current_language('hi')
    assert 'कॉर्पस' in lang_utils.get_text('welcome_title')

def test_content_types():
    """Test content types functionality"""
    lang_utils = LanguageUtils()
    content_types = lang_utils.get_content_types()
    assert len(content_types) > 0
    assert any(ct['code'] == 'proverb' for ct in content_types)
    assert any(ct['code'] == 'recipe' for ct in content_types)
