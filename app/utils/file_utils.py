import os
import uuid
import hashlib
from datetime import datetime
from typing import Optional, Tuple
import logging
from PIL import Image
import io

class FileUtils:
    """File utilities for handling uploads and file operations"""
    
    def __init__(self, upload_dir: str = "data/uploads", max_file_size: int = 10 * 1024 * 1024):
        """Initialize file utilities"""
        self.upload_dir = upload_dir
        self.max_file_size = max_file_size  # 10MB default
        self.allowed_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'}
        self.ensure_upload_directory()
        
        # Setup logging
        self.logger = logging.getLogger(__name__)
    
    def ensure_upload_directory(self):
        """Ensure upload directory exists"""
        os.makedirs(self.upload_dir, exist_ok=True)
    
    def save_uploaded_image(self, uploaded_file) -> Optional[str]:
        """Save uploaded image file and return the file path"""
        try:
            if uploaded_file is None:
                return None
            
            # Validate file
            if not self._validate_file(uploaded_file):
                self.logger.error(f"Invalid file: {uploaded_file.name}")
                return None
            
            # Generate unique filename
            file_extension = self._get_file_extension(uploaded_file.name)
            unique_filename = self._generate_unique_filename(file_extension)
            file_path = os.path.join(self.upload_dir, unique_filename)
            
            # Save file
            with open(file_path, 'wb') as f:
                f.write(uploaded_file.getbuffer())
            
            # Optimize image for web (optional)
            self._optimize_image(file_path)
            
            self.logger.info(f"Image saved successfully: {file_path}")
            return file_path
            
        except Exception as e:
            self.logger.error(f"Error saving uploaded image: {e}")
            return None
    
    def _validate_file(self, uploaded_file) -> bool:
        """Validate uploaded file"""
        try:
            # Check file size
            if uploaded_file.size > self.max_file_size:
                self.logger.warning(f"File too large: {uploaded_file.size} bytes")
                return False
            
            # Check file extension
            file_extension = self._get_file_extension(uploaded_file.name)
            if file_extension.lower() not in self.allowed_extensions:
                self.logger.warning(f"Invalid file extension: {file_extension}")
                return False
            
            # Check if file is actually an image
            try:
                image = Image.open(io.BytesIO(uploaded_file.getbuffer()))
                image.verify()
                return True
            except Exception:
                self.logger.warning(f"File is not a valid image: {uploaded_file.name}")
                return False
                
        except Exception as e:
            self.logger.error(f"Error validating file: {e}")
            return False
    
    def _get_file_extension(self, filename: str) -> str:
        """Get file extension from filename"""
        return os.path.splitext(filename)[1]
    
    def _generate_unique_filename(self, extension: str) -> str:
        """Generate unique filename with timestamp and UUID"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        unique_id = str(uuid.uuid4())[:8]
        return f"img_{timestamp}_{unique_id}{extension}"
    
    def _optimize_image(self, file_path: str):
        """Optimize image for web display (reduce size while maintaining quality)"""
        try:
            with Image.open(file_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Resize if too large (max 1920x1080)
                max_width, max_height = 1920, 1080
                if img.width > max_width or img.height > max_height:
                    img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
                
                # Save optimized image
                img.save(file_path, 'JPEG', quality=85, optimize=True)
                
        except Exception as e:
            self.logger.warning(f"Could not optimize image {file_path}: {e}")
    
    def get_file_info(self, file_path: str) -> Optional[dict]:
        """Get information about a file"""
        try:
            if not os.path.exists(file_path):
                return None
            
            stat = os.stat(file_path)
            
            # Get image dimensions if it's an image
            dimensions = None
            try:
                with Image.open(file_path) as img:
                    dimensions = (img.width, img.height)
            except Exception:
                pass
            
            return {
                'path': file_path,
                'size': stat.st_size,
                'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                'dimensions': dimensions,
                'extension': self._get_file_extension(file_path)
            }
            
        except Exception as e:
            self.logger.error(f"Error getting file info: {e}")
            return None
    
    def delete_file(self, file_path: str) -> bool:
        """Delete a file"""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                self.logger.info(f"File deleted: {file_path}")
                return True
            return False
        except Exception as e:
            self.logger.error(f"Error deleting file {file_path}: {e}")
            return False
    
    def get_file_hash(self, file_path: str) -> Optional[str]:
        """Get SHA-256 hash of a file"""
        try:
            if not os.path.exists(file_path):
                return None
            
            hash_sha256 = hashlib.sha256()
            with open(file_path, "rb") as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_sha256.update(chunk)
            
            return hash_sha256.hexdigest()
            
        except Exception as e:
            self.logger.error(f"Error calculating file hash: {e}")
            return None
    
    def create_thumbnail(self, file_path: str, size: Tuple[int, int] = (200, 200)) -> Optional[str]:
        """Create a thumbnail of an image"""
        try:
            if not os.path.exists(file_path):
                return None
            
            # Generate thumbnail path
            filename = os.path.basename(file_path)
            name, ext = os.path.splitext(filename)
            thumbnail_filename = f"{name}_thumb{ext}"
            thumbnail_path = os.path.join(self.upload_dir, thumbnail_filename)
            
            # Create thumbnail
            with Image.open(file_path) as img:
                # Convert to RGB if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    img = img.convert('RGB')
                
                # Create thumbnail
                img.thumbnail(size, Image.Resampling.LANCZOS)
                img.save(thumbnail_path, 'JPEG', quality=85)
            
            return thumbnail_path
            
        except Exception as e:
            self.logger.error(f"Error creating thumbnail: {e}")
            return None
    
    def get_storage_stats(self) -> dict:
        """Get storage statistics for uploaded files"""
        try:
            total_files = 0
            total_size = 0
            file_types = {}
            
            if os.path.exists(self.upload_dir):
                for filename in os.listdir(self.upload_dir):
                    file_path = os.path.join(self.upload_dir, filename)
                    if os.path.isfile(file_path):
                        total_files += 1
                        total_size += os.path.getsize(file_path)
                        
                        # Count file types
                        ext = self._get_file_extension(filename).lower()
                        file_types[ext] = file_types.get(ext, 0) + 1
            
            return {
                'total_files': total_files,
                'total_size_bytes': total_size,
                'total_size_mb': round(total_size / (1024 * 1024), 2),
                'file_types': file_types,
                'upload_directory': self.upload_dir
            }
            
        except Exception as e:
            self.logger.error(f"Error getting storage stats: {e}")
            return {
                'total_files': 0,
                'total_size_bytes': 0,
                'total_size_mb': 0,
                'file_types': {},
                'upload_directory': self.upload_dir
            }
    
    def cleanup_old_files(self, days_old: int = 30) -> int:
        """Clean up files older than specified days"""
        try:
            import time
            current_time = time.time()
            cutoff_time = current_time - (days_old * 24 * 60 * 60)
            
            deleted_count = 0
            
            if os.path.exists(self.upload_dir):
                for filename in os.listdir(self.upload_dir):
                    file_path = os.path.join(self.upload_dir, filename)
                    if os.path.isfile(file_path):
                        file_time = os.path.getmtime(file_path)
                        if file_time < cutoff_time:
                            if self.delete_file(file_path):
                                deleted_count += 1
            
            self.logger.info(f"Cleaned up {deleted_count} old files")
            return deleted_count
            
        except Exception as e:
            self.logger.error(f"Error cleaning up old files: {e}")
            return 0
    
    def validate_image_file(self, file_path: str) -> bool:
        """Validate if a file is a valid image"""
        try:
            with Image.open(file_path) as img:
                img.verify()
            return True
        except Exception:
            return False
    
    def get_image_dimensions(self, file_path: str) -> Optional[Tuple[int, int]]:
        """Get image dimensions"""
        try:
            with Image.open(file_path) as img:
                return (img.width, img.height)
        except Exception as e:
            self.logger.error(f"Error getting image dimensions: {e}")
            return None
