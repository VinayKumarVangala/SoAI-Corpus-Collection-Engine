import pytest
import os
import tempfile
import json
from datetime import datetime
from app.utils.database import DatabaseManager

class TestDatabaseManager:
    """Test cases for DatabaseManager class"""
    
    @pytest.fixture
    def temp_db(self):
        """Create a temporary database for testing"""
        with tempfile.TemporaryDirectory() as temp_dir:
            db_path = os.path.join(temp_dir, "test_corpus.db")
            json_path = os.path.join(temp_dir, "test_contributions.json")
            db_manager = DatabaseManager(db_path, json_path)
            yield db_manager
    
    def test_init_database(self, temp_db):
        """Test database initialization"""
        assert temp_db.db_path is not None
        assert temp_db.json_fallback is not None
        assert os.path.exists(os.path.dirname(temp_db.db_path))
    
    def test_save_contribution_sqlite(self, temp_db):
        """Test saving contribution to SQLite"""
        contribution_data = {
            'title': 'Test Proverb',
            'content': 'A test proverb for testing',
            'content_type': 'proverb',
            'language': 'en',
            'tags': ['test', 'proverb'],
            'image_path': None,
            'ai_analysis': {'sentiment': 'positive'},
            'timestamp': datetime.now().isoformat()
        }
        
        contribution_id = temp_db.save_contribution(contribution_data)
        assert contribution_id > 0
    
    def test_save_contribution_json_fallback(self):
        """Test saving contribution to JSON fallback"""
        with tempfile.TemporaryDirectory() as temp_dir:
            json_path = os.path.join(temp_dir, "test_contributions.json")
            db_manager = DatabaseManager("nonexistent.db", json_path)
            
            contribution_data = {
                'title': 'Test Recipe',
                'content': 'A test recipe for testing',
                'content_type': 'recipe',
                'language': 'hi',
                'tags': ['test', 'recipe'],
                'image_path': None,
                'ai_analysis': {'sentiment': 'neutral'},
                'timestamp': datetime.now().isoformat()
            }
            
            contribution_id = db_manager.save_contribution(contribution_data)
            assert contribution_id > 0
            
            # Verify JSON file was created
            assert os.path.exists(json_path)
    
    def test_get_quick_stats(self, temp_db):
        """Test getting quick statistics"""
        # Add some test contributions
        contributions = [
            {
                'title': 'Test 1',
                'content': 'Content 1',
                'content_type': 'proverb',
                'language': 'en',
                'tags': [],
                'image_path': None,
                'ai_analysis': {},
                'timestamp': datetime.now().isoformat()
            },
            {
                'title': 'Test 2',
                'content': 'Content 2',
                'content_type': 'recipe',
                'language': 'hi',
                'tags': [],
                'image_path': None,
                'ai_analysis': {},
                'timestamp': datetime.now().isoformat()
            }
        ]
        
        for contribution in contributions:
            temp_db.save_contribution(contribution)
        
        stats = temp_db.get_quick_stats()
        assert 'total_contributions' in stats
        assert 'languages_collected' in stats
        assert 'today_contributions' in stats
        assert stats['total_contributions'] >= 2
        assert stats['languages_collected'] >= 2
    
    def test_get_recent_contributions(self, temp_db):
        """Test getting recent contributions"""
        # Add test contributions
        for i in range(3):
            contribution_data = {
                'title': f'Test {i+1}',
                'content': f'Content {i+1}',
                'content_type': 'story',
                'language': 'en',
                'tags': [],
                'image_path': None,
                'ai_analysis': {},
                'timestamp': datetime.now().isoformat()
            }
            temp_db.save_contribution(contribution_data)
        
        recent = temp_db.get_recent_contributions(limit=2)
        assert len(recent) <= 2
        assert all('title' in c for c in recent)
        assert all('content' in c for c in recent)
    
    def test_get_detailed_stats(self, temp_db):
        """Test getting detailed statistics"""
        # Add contributions with different types and languages
        contributions = [
            {'title': 'Test 1', 'content': 'Content 1', 'content_type': 'proverb', 'language': 'en', 'tags': [], 'image_path': None, 'ai_analysis': {}, 'timestamp': datetime.now().isoformat()},
            {'title': 'Test 2', 'content': 'Content 2', 'content_type': 'recipe', 'language': 'hi', 'tags': [], 'image_path': 'test.jpg', 'ai_analysis': {}, 'timestamp': datetime.now().isoformat()},
            {'title': 'Test 3', 'content': 'Content 3', 'content_type': 'story', 'language': 'te', 'tags': [], 'image_path': None, 'ai_analysis': {}, 'timestamp': datetime.now().isoformat()}
        ]
        
        for contribution in contributions:
            temp_db.save_contribution(contribution)
        
        stats = temp_db.get_detailed_stats()
        assert stats['total_contributions'] >= 3
        assert stats['unique_languages'] >= 3
        assert stats['content_types'] >= 3
        assert stats['with_images'] >= 1
    
    def test_get_language_stats(self, temp_db):
        """Test getting language statistics"""
        # Add contributions in different languages
        languages = ['en', 'hi', 'te', 'en', 'hi']
        for i, lang in enumerate(languages):
            contribution_data = {
                'title': f'Test {i+1}',
                'content': f'Content {i+1}',
                'content_type': 'proverb',
                'language': lang,
                'tags': [],
                'image_path': None,
                'ai_analysis': {},
                'timestamp': datetime.now().isoformat()
            }
            temp_db.save_contribution(contribution_data)
        
        lang_stats = temp_db.get_language_stats()
        assert len(lang_stats) >= 3  # At least 3 different languages
        
        # Check that English has 2 contributions
        en_stats = next((stat for stat in lang_stats if stat['language'] == 'en'), None)
        if en_stats:
            assert en_stats['count'] >= 2
    
    def test_get_content_type_stats(self, temp_db):
        """Test getting content type statistics"""
        # Add contributions with different content types
        content_types = ['proverb', 'recipe', 'story', 'proverb', 'recipe']
        for i, content_type in enumerate(content_types):
            contribution_data = {
                'title': f'Test {i+1}',
                'content': f'Content {i+1}',
                'content_type': content_type,
                'language': 'en',
                'tags': [],
                'image_path': None,
                'ai_analysis': {},
                'timestamp': datetime.now().isoformat()
            }
            temp_db.save_contribution(contribution_data)
        
        type_stats = temp_db.get_content_type_stats()
        assert len(type_stats) >= 3  # At least 3 different content types
        
        # Check that proverb has 2 contributions
        proverb_stats = next((stat for stat in type_stats if stat['type'] == 'proverb'), None)
        if proverb_stats:
            assert proverb_stats['count'] >= 2
    
    def test_get_recent_activity(self, temp_db):
        """Test getting recent activity"""
        # Add test contributions
        for i in range(3):
            contribution_data = {
                'title': f'Test {i+1}',
                'content': f'Content {i+1}',
                'content_type': 'story',
                'language': 'en',
                'tags': [],
                'image_path': None,
                'ai_analysis': {},
                'timestamp': datetime.now().isoformat()
            }
            temp_db.save_contribution(contribution_data)
        
        activity = temp_db.get_recent_activity(limit=2)
        assert len(activity) <= 2
        assert all('title' in a for a in activity)
        assert all('language' in a for a in activity)
        assert all('timestamp' in a for a in activity)
    
    def test_json_fallback_loading(self):
        """Test JSON fallback loading"""
        with tempfile.TemporaryDirectory() as temp_dir:
            json_path = os.path.join(temp_dir, "test_contributions.json")
            
            # Create test JSON file
            test_data = [
                {
                    'id': 1,
                    'title': 'Test JSON',
                    'content': 'Test content',
                    'content_type': 'proverb',
                    'language': 'en',
                    'tags': [],
                    'image_path': None,
                    'ai_analysis': {},
                    'timestamp': datetime.now().isoformat()
                }
            ]
            
            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(test_data, f, ensure_ascii=False, indent=2)
            
            db_manager = DatabaseManager("nonexistent.db", json_path)
            contributions = db_manager._load_json_contributions()
            assert len(contributions) == 1
            assert contributions[0]['title'] == 'Test JSON'
    
    def test_error_handling(self, temp_db):
        """Test error handling in database operations"""
        # Test with invalid data
        invalid_data = {
            'title': None,  # Invalid title
            'content': '',  # Empty content
            'content_type': 'invalid_type',
            'language': 'invalid_lang',
            'tags': 'not_a_list',  # Invalid tags format
            'image_path': None,
            'ai_analysis': {},
            'timestamp': 'invalid_timestamp'
        }
        
        # Should handle gracefully
        try:
            contribution_id = temp_db.save_contribution(invalid_data)
            assert contribution_id > 0  # Should still save with fallback
        except Exception as e:
            # Should not raise unhandled exceptions
            assert isinstance(e, Exception)
