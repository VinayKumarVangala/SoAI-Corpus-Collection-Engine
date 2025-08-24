import sqlite3
import json
import os
from datetime import datetime, date
from typing import Dict, List, Optional, Any
import logging

class DatabaseManager:
    """Database manager for handling corpus contributions with SQLite and JSON fallback"""
    
    def __init__(self, db_path: str = "data/corpus.db", json_fallback: str = "data/contributions.json"):
        """Initialize database manager with SQLite and JSON fallback"""
        self.db_path = db_path
        self.json_fallback = json_fallback
        
        # Setup logging first
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
        self.ensure_data_directory()
        self.init_database()
    
    def ensure_data_directory(self):
        """Ensure data directory exists"""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        os.makedirs(os.path.dirname(self.json_fallback), exist_ok=True)
    
    def init_database(self):
        """Initialize SQLite database with required tables"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                
                # Create contributions table
                cursor.execute('''
                    CREATE TABLE IF NOT EXISTS contributions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        content TEXT NOT NULL,
                        content_type TEXT NOT NULL,
                        language TEXT NOT NULL,
                        tags TEXT,
                        image_path TEXT,
                        ai_analysis TEXT,
                        timestamp TEXT NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                ''')
                
                # Create indexes for better performance
                cursor.execute('CREATE INDEX IF NOT EXISTS idx_language ON contributions(language)')
                cursor.execute('CREATE INDEX IF NOT EXISTS idx_content_type ON contributions(content_type)')
                cursor.execute('CREATE INDEX IF NOT EXISTS idx_timestamp ON contributions(timestamp)')
                
                conn.commit()
                self.logger.info("Database initialized successfully")
                
        except Exception as e:
            self.logger.error(f"Failed to initialize SQLite database: {e}")
            # Fallback to JSON storage
            self.use_json_fallback = True
        else:
            self.use_json_fallback = False
    
    def save_contribution(self, contribution_data: Dict[str, Any]) -> int:
        """Save a contribution to the database"""
        try:
            if self.use_json_fallback:
                return self._save_to_json(contribution_data)
            else:
                return self._save_to_sqlite(contribution_data)
        except Exception as e:
            self.logger.error(f"Failed to save contribution: {e}")
            # Fallback to JSON if SQLite fails
            return self._save_to_json(contribution_data)
    
    def _save_to_sqlite(self, contribution_data: Dict[str, Any]) -> int:
        """Save contribution to SQLite database"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO contributions 
                (title, content, content_type, language, tags, image_path, ai_analysis, timestamp)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                contribution_data['title'],
                contribution_data['content'],
                contribution_data['content_type'],
                contribution_data['language'],
                json.dumps(contribution_data.get('tags', [])),
                contribution_data.get('image_path'),
                json.dumps(contribution_data.get('ai_analysis', {})),
                contribution_data['timestamp']
            ))
            
            conn.commit()
            return cursor.lastrowid
    
    def _save_to_json(self, contribution_data: Dict[str, Any]) -> int:
        """Save contribution to JSON file (fallback)"""
        contributions = self._load_json_contributions()
        
        # Generate ID
        contribution_id = len(contributions) + 1
        contribution_data['id'] = contribution_id
        
        contributions.append(contribution_data)
        
        with open(self.json_fallback, 'w', encoding='utf-8') as f:
            json.dump(contributions, f, ensure_ascii=False, indent=2)
        
        return contribution_id
    
    def _load_json_contributions(self) -> List[Dict[str, Any]]:
        """Load contributions from JSON file"""
        if os.path.exists(self.json_fallback):
            try:
                with open(self.json_fallback, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                self.logger.error(f"Failed to load JSON contributions: {e}")
        
        return []
    
    def get_quick_stats(self) -> Dict[str, int]:
        """Get quick statistics for the home page"""
        try:
            if self.use_json_fallback:
                return self._get_quick_stats_json()
            else:
                return self._get_quick_stats_sqlite()
        except Exception as e:
            self.logger.error(f"Failed to get quick stats: {e}")
            return self._get_quick_stats_json()
    
    def _get_quick_stats_sqlite(self) -> Dict[str, int]:
        """Get quick stats from SQLite"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Total contributions
            cursor.execute('SELECT COUNT(*) FROM contributions')
            total_contributions = cursor.fetchone()[0]
            
            # Unique languages
            cursor.execute('SELECT COUNT(DISTINCT language) FROM contributions')
            languages_collected = cursor.fetchone()[0]
            
            # Today's contributions
            today = date.today().isoformat()
            cursor.execute('SELECT COUNT(*) FROM contributions WHERE DATE(timestamp) = ?', (today,))
            today_contributions = cursor.fetchone()[0]
            
            return {
                'total_contributions': total_contributions,
                'languages_collected': languages_collected,
                'today_contributions': today_contributions
            }
    
    def _get_quick_stats_json(self) -> Dict[str, int]:
        """Get quick stats from JSON"""
        contributions = self._load_json_contributions()
        
        total_contributions = len(contributions)
        languages_collected = len(set(c.get('language', '') for c in contributions))
        
        # Today's contributions
        today = date.today().isoformat()
        today_contributions = sum(
            1 for c in contributions 
            if c.get('timestamp', '').startswith(today)
        )
        
        return {
            'total_contributions': total_contributions,
            'languages_collected': languages_collected,
            'today_contributions': today_contributions
        }
    
    def get_recent_contributions(self, limit: int = 5) -> List[Dict[str, Any]]:
        """Get recent contributions"""
        try:
            if self.use_json_fallback:
                return self._get_recent_contributions_json(limit)
            else:
                return self._get_recent_contributions_sqlite(limit)
        except Exception as e:
            self.logger.error(f"Failed to get recent contributions: {e}")
            return self._get_recent_contributions_json(limit)
    
    def _get_recent_contributions_sqlite(self, limit: int) -> List[Dict[str, Any]]:
        """Get recent contributions from SQLite"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, title, content, language, image_path, timestamp
                FROM contributions 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (limit,))
            
            rows = cursor.fetchall()
            return [
                {
                    'id': row[0],
                    'title': row[1],
                    'content': row[2],
                    'language': row[3],
                    'image_path': row[4],
                    'timestamp': row[5]
                }
                for row in rows
            ]
    
    def _get_recent_contributions_json(self, limit: int) -> List[Dict[str, Any]]:
        """Get recent contributions from JSON"""
        contributions = self._load_json_contributions()
        
        # Sort by timestamp and get recent ones
        sorted_contributions = sorted(
            contributions, 
            key=lambda x: x.get('timestamp', ''), 
            reverse=True
        )
        
        return sorted_contributions[:limit]
    
    def get_detailed_stats(self) -> Dict[str, int]:
        """Get detailed statistics for dashboard"""
        try:
            if self.use_json_fallback:
                return self._get_detailed_stats_json()
            else:
                return self._get_detailed_stats_sqlite()
        except Exception as e:
            self.logger.error(f"Failed to get detailed stats: {e}")
            return self._get_detailed_stats_json()
    
    def _get_detailed_stats_sqlite(self) -> Dict[str, int]:
        """Get detailed stats from SQLite"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Total contributions
            cursor.execute('SELECT COUNT(*) FROM contributions')
            total_contributions = cursor.fetchone()[0]
            
            # Unique languages
            cursor.execute('SELECT COUNT(DISTINCT language) FROM contributions')
            unique_languages = cursor.fetchone()[0]
            
            # Content types
            cursor.execute('SELECT COUNT(DISTINCT content_type) FROM contributions')
            content_types = cursor.fetchone()[0]
            
            # With images
            cursor.execute('SELECT COUNT(*) FROM contributions WHERE image_path IS NOT NULL')
            with_images = cursor.fetchone()[0]
            
            return {
                'total_contributions': total_contributions,
                'unique_languages': unique_languages,
                'content_types': content_types,
                'with_images': with_images
            }
    
    def _get_detailed_stats_json(self) -> Dict[str, int]:
        """Get detailed stats from JSON"""
        contributions = self._load_json_contributions()
        
        total_contributions = len(contributions)
        unique_languages = len(set(c.get('language', '') for c in contributions))
        content_types = len(set(c.get('content_type', '') for c in contributions))
        with_images = sum(1 for c in contributions if c.get('image_path'))
        
        return {
            'total_contributions': total_contributions,
            'unique_languages': unique_languages,
            'content_types': content_types,
            'with_images': with_images
        }
    
    def get_language_stats(self) -> List[Dict[str, Any]]:
        """Get language distribution statistics"""
        try:
            if self.use_json_fallback:
                return self._get_language_stats_json()
            else:
                return self._get_language_stats_sqlite()
        except Exception as e:
            self.logger.error(f"Failed to get language stats: {e}")
            return self._get_language_stats_json()
    
    def _get_language_stats_sqlite(self) -> List[Dict[str, Any]]:
        """Get language stats from SQLite"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT language, COUNT(*) as count
                FROM contributions 
                GROUP BY language 
                ORDER BY count DESC
            ''')
            
            rows = cursor.fetchall()
            return [{'language': row[0], 'count': row[1]} for row in rows]
    
    def _get_language_stats_json(self) -> List[Dict[str, Any]]:
        """Get language stats from JSON"""
        contributions = self._load_json_contributions()
        
        language_counts = {}
        for contribution in contributions:
            language = contribution.get('language', 'Unknown')
            language_counts[language] = language_counts.get(language, 0) + 1
        
        return [
            {'language': lang, 'count': count}
            for lang, count in sorted(language_counts.items(), key=lambda x: x[1], reverse=True)
        ]
    
    def get_content_type_stats(self) -> List[Dict[str, Any]]:
        """Get content type distribution statistics"""
        try:
            if self.use_json_fallback:
                return self._get_content_type_stats_json()
            else:
                return self._get_content_type_stats_sqlite()
        except Exception as e:
            self.logger.error(f"Failed to get content type stats: {e}")
            return self._get_content_type_stats_json()
    
    def _get_content_type_stats_sqlite(self) -> List[Dict[str, Any]]:
        """Get content type stats from SQLite"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT content_type, COUNT(*) as count
                FROM contributions 
                GROUP BY content_type 
                ORDER BY count DESC
            ''')
            
            rows = cursor.fetchall()
            return [{'type': row[0], 'count': row[1]} for row in rows]
    
    def _get_content_type_stats_json(self) -> List[Dict[str, Any]]:
        """Get content type stats from JSON"""
        contributions = self._load_json_contributions()
        
        type_counts = {}
        for contribution in contributions:
            content_type = contribution.get('content_type', 'Unknown')
            type_counts[content_type] = type_counts.get(content_type, 0) + 1
        
        return [
            {'type': content_type, 'count': count}
            for content_type, count in sorted(type_counts.items(), key=lambda x: x[1], reverse=True)
        ]
    
    def get_recent_activity(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent activity for dashboard"""
        try:
            if self.use_json_fallback:
                return self._get_recent_activity_json(limit)
            else:
                return self._get_recent_activity_sqlite(limit)
        except Exception as e:
            self.logger.error(f"Failed to get recent activity: {e}")
            return self._get_recent_activity_json(limit)
    
    def _get_recent_activity_sqlite(self, limit: int) -> List[Dict[str, Any]]:
        """Get recent activity from SQLite"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT title, language, timestamp
                FROM contributions 
                ORDER BY timestamp DESC 
                LIMIT ?
            ''', (limit,))
            
            rows = cursor.fetchall()
            return [
                {
                    'title': row[0],
                    'language': row[1],
                    'timestamp': row[2]
                }
                for row in rows
            ]
    
    def _get_recent_activity_json(self, limit: int) -> List[Dict[str, Any]]:
        """Get recent activity from JSON"""
        contributions = self._load_json_contributions()
        
        # Sort by timestamp and get recent ones
        sorted_contributions = sorted(
            contributions, 
            key=lambda x: x.get('timestamp', ''), 
            reverse=True
        )
        
        return [
            {
                'title': c.get('title', ''),
                'language': c.get('language', ''),
                'timestamp': c.get('timestamp', '')
            }
            for c in sorted_contributions[:limit]
        ]
