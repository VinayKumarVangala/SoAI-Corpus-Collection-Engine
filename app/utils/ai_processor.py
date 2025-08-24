import re
import json
import logging
from typing import Dict, List, Optional, Any
from datetime import datetime

# Import Hugging Face libraries (with fallback for offline mode)
try:
    from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
    from transformers import AutoModelForTokenClassification
    import torch
    HUGGING_FACE_AVAILABLE = True
except ImportError:
    HUGGING_FACE_AVAILABLE = False
    logging.warning("Hugging Face transformers not available. Using fallback text analysis.")

class AIProcessor:
    """AI processor for text analysis using open-source models"""
    
    def __init__(self):
        """Initialize AI processor with models and fallback methods"""
        self.logger = logging.getLogger(__name__)
        self.models_loaded = False
        
        # Initialize models if available
        if HUGGING_FACE_AVAILABLE:
            self._load_models()
        else:
            self.logger.info("Using fallback text analysis methods")
    
    def _load_models(self):
        """Load Hugging Face models for text analysis"""
        try:
            # Language detection model
            self.language_detector = pipeline(
                "text-classification",
                model="papluca/xlm-roberta-base-language-detection",
                return_all_scores=True
            )
            
            # Sentiment analysis model
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest"
            )
            
            # Text classification for content type
            self.text_classifier = pipeline(
                "text-classification",
                model="facebook/bart-large-mnli"
            )
            
            self.models_loaded = True
            self.logger.info("AI models loaded successfully")
            
        except Exception as e:
            self.logger.error(f"Failed to load AI models: {e}")
            self.models_loaded = False
    
    def analyze_text(self, text: str, language_code: str = None) -> Dict[str, Any]:
        """Analyze text using AI models and return comprehensive analysis"""
        try:
            analysis = {
                'timestamp': datetime.now().isoformat(),
                'text_length': len(text),
                'word_count': len(text.split()),
                'language_detected': language_code,
                'sentiment': None,
                'content_type_prediction': None,
                'key_phrases': [],
                'readability_score': None,
                'cultural_indicators': []
            }
            
            # Language detection (if not provided)
            if not language_code and self.models_loaded:
                detected_lang = self._detect_language(text)
                analysis['language_detected'] = detected_lang
            
            # Sentiment analysis
            if self.models_loaded:
                analysis['sentiment'] = self._analyze_sentiment(text)
            else:
                analysis['sentiment'] = self._fallback_sentiment_analysis(text)
            
            # Content type prediction
            if self.models_loaded:
                analysis['content_type_prediction'] = self._predict_content_type(text)
            else:
                analysis['content_type_prediction'] = self._fallback_content_type_prediction(text)
            
            # Key phrases extraction
            analysis['key_phrases'] = self._extract_key_phrases(text)
            
            # Readability score
            analysis['readability_score'] = self._calculate_readability(text)
            
            # Cultural indicators
            analysis['cultural_indicators'] = self._detect_cultural_indicators(text, language_code)
            
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error in text analysis: {e}")
            return self._fallback_analysis(text, language_code)
    
    def _detect_language(self, text: str) -> str:
        """Detect language using Hugging Face model"""
        try:
            if not self.models_loaded:
                return "unknown"
            
            result = self.language_detector(text[:512])  # Limit text length
            if result and len(result) > 0:
                # Get the language with highest confidence
                best_match = max(result[0], key=lambda x: x['score'])
                return best_match['label']
            
            return "unknown"
            
        except Exception as e:
            self.logger.error(f"Language detection failed: {e}")
            return "unknown"
    
    def _analyze_sentiment(self, text: str) -> Dict[str, Any]:
        """Analyze sentiment using Hugging Face model"""
        try:
            if not self.models_loaded:
                return self._fallback_sentiment_analysis(text)
            
            result = self.sentiment_analyzer(text[:512])
            if result:
                return {
                    'label': result[0]['label'],
                    'score': result[0]['score'],
                    'confidence': 'high' if result[0]['score'] > 0.8 else 'medium'
                }
            
            return {'label': 'neutral', 'score': 0.5, 'confidence': 'low'}
            
        except Exception as e:
            self.logger.error(f"Sentiment analysis failed: {e}")
            return self._fallback_sentiment_analysis(text)
    
    def _predict_content_type(self, text: str) -> Dict[str, Any]:
        """Predict content type using Hugging Face model"""
        try:
            if not self.models_loaded:
                return self._fallback_content_type_prediction(text)
            
            # Define content type candidates
            candidate_labels = [
                "proverb", "recipe", "story", "poem", "joke", 
                "cultural reference", "historical fact", "personal experience"
            ]
            
            result = self.text_classifier(text[:512], candidate_labels)
            if result:
                return {
                    'predicted_type': result['labels'][0],
                    'confidence': result['scores'][0],
                    'all_scores': dict(zip(result['labels'], result['scores']))
                }
            
            return {'predicted_type': 'text', 'confidence': 0.5, 'all_scores': {}}
            
        except Exception as e:
            self.logger.error(f"Content type prediction failed: {e}")
            return self._fallback_content_type_prediction(text)
    
    def _extract_key_phrases(self, text: str) -> List[str]:
        """Extract key phrases from text"""
        try:
            # Simple key phrase extraction using frequency and position
            words = re.findall(r'\b\w+\b', text.lower())
            
            # Remove common stop words
            stop_words = {
                'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
                'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
                'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
                'should', 'may', 'might', 'must', 'can', 'this', 'that', 'these', 'those'
            }
            
            # Filter out stop words and short words
            filtered_words = [word for word in words if word not in stop_words and len(word) > 3]
            
            # Count frequency
            word_freq = {}
            for word in filtered_words:
                word_freq[word] = word_freq.get(word, 0) + 1
            
            # Get top phrases
            sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
            key_phrases = [word for word, freq in sorted_words[:5] if freq > 1]
            
            return key_phrases
            
        except Exception as e:
            self.logger.error(f"Key phrase extraction failed: {e}")
            return []
    
    def _calculate_readability(self, text: str) -> Dict[str, Any]:
        """Calculate readability score using Flesch Reading Ease"""
        try:
            sentences = len(re.split(r'[.!?]+', text))
            words = len(text.split())
            syllables = self._count_syllables(text)
            
            if sentences > 0 and words > 0:
                # Flesch Reading Ease formula
                flesch_score = 206.835 - (1.015 * (words / sentences)) - (84.6 * (syllables / words))
                flesch_score = max(0, min(100, flesch_score))
                
                # Determine readability level
                if flesch_score >= 90:
                    level = "Very Easy"
                elif flesch_score >= 80:
                    level = "Easy"
                elif flesch_score >= 70:
                    level = "Fairly Easy"
                elif flesch_score >= 60:
                    level = "Standard"
                elif flesch_score >= 50:
                    level = "Fairly Difficult"
                elif flesch_score >= 30:
                    level = "Difficult"
                else:
                    level = "Very Difficult"
                
                return {
                    'flesch_score': round(flesch_score, 2),
                    'level': level,
                    'sentences': sentences,
                    'words': words,
                    'syllables': syllables
                }
            
            return {'flesch_score': 0, 'level': 'Unknown', 'sentences': 0, 'words': 0, 'syllables': 0}
            
        except Exception as e:
            self.logger.error(f"Readability calculation failed: {e}")
            return {'flesch_score': 0, 'level': 'Error', 'sentences': 0, 'words': 0, 'syllables': 0}
    
    def _count_syllables(self, text: str) -> int:
        """Count syllables in text (simplified method)"""
        try:
            text = text.lower()
            count = 0
            vowels = "aeiouy"
            on_vowel = False
            
            for char in text:
                is_vowel = char in vowels
                if is_vowel and not on_vowel:
                    count += 1
                on_vowel = is_vowel
            
            # Adjust for common patterns
            if text.endswith('e'):
                count -= 1
            if count == 0:
                count = 1
            
            return count
            
        except Exception:
            return len(text.split())  # Fallback to word count
    
    def _detect_cultural_indicators(self, text: str, language_code: str) -> List[str]:
        """Detect cultural indicators in text"""
        indicators = []
        
        try:
            # Religious references
            religious_terms = ['god', 'goddess', 'temple', 'prayer', 'worship', 'festival', 'ceremony']
            if any(term in text.lower() for term in religious_terms):
                indicators.append('religious_content')
            
            # Food and cuisine
            food_terms = ['recipe', 'cook', 'food', 'dish', 'spice', 'ingredient', 'kitchen']
            if any(term in text.lower() for term in food_terms):
                indicators.append('culinary_content')
            
            # Traditional practices
            traditional_terms = ['tradition', 'custom', 'ritual', 'ceremony', 'festival', 'celebration']
            if any(term in text.lower() for term in traditional_terms):
                indicators.append('traditional_practices')
            
            # Historical references
            historical_terms = ['history', 'ancient', 'old', 'past', 'ancestor', 'heritage']
            if any(term in text.lower() for term in historical_terms):
                indicators.append('historical_content')
            
            # Language-specific indicators
            if language_code:
                indicators.append(f'language_{language_code}')
            
            return indicators
            
        except Exception as e:
            self.logger.error(f"Cultural indicator detection failed: {e}")
            return []
    
    def _fallback_sentiment_analysis(self, text: str) -> Dict[str, Any]:
        """Fallback sentiment analysis using simple heuristics"""
        try:
            positive_words = ['good', 'great', 'excellent', 'wonderful', 'amazing', 'beautiful', 'love', 'happy']
            negative_words = ['bad', 'terrible', 'awful', 'horrible', 'sad', 'angry', 'hate', 'disappointing']
            
            text_lower = text.lower()
            positive_count = sum(1 for word in positive_words if word in text_lower)
            negative_count = sum(1 for word in negative_words if word in text_lower)
            
            if positive_count > negative_count:
                return {'label': 'POSITIVE', 'score': 0.7, 'confidence': 'low'}
            elif negative_count > positive_count:
                return {'label': 'NEGATIVE', 'score': 0.7, 'confidence': 'low'}
            else:
                return {'label': 'NEUTRAL', 'score': 0.5, 'confidence': 'low'}
                
        except Exception:
            return {'label': 'NEUTRAL', 'score': 0.5, 'confidence': 'low'}
    
    def _fallback_content_type_prediction(self, text: str) -> Dict[str, Any]:
        """Fallback content type prediction using keyword matching"""
        try:
            text_lower = text.lower()
            
            # Define content type keywords
            content_keywords = {
                'proverb': ['proverb', 'saying', 'wisdom', 'quote'],
                'recipe': ['recipe', 'cook', 'ingredient', 'food', 'dish'],
                'story': ['story', 'tale', 'narrative', 'once upon'],
                'poem': ['poem', 'poetry', 'verse', 'rhyme'],
                'joke': ['joke', 'funny', 'humor', 'laugh'],
                'cultural reference': ['culture', 'tradition', 'custom', 'festival'],
                'historical fact': ['history', 'ancient', 'past', 'historical'],
                'personal experience': ['i', 'me', 'my', 'experience', 'happened']
            }
            
            scores = {}
            for content_type, keywords in content_keywords.items():
                score = sum(1 for keyword in keywords if keyword in text_lower)
                scores[content_type] = score
            
            if scores:
                best_type = max(scores, key=scores.get)
                confidence = min(0.9, scores[best_type] / 3)  # Normalize confidence
                return {
                    'predicted_type': best_type,
                    'confidence': confidence,
                    'all_scores': scores
                }
            
            return {'predicted_type': 'text', 'confidence': 0.3, 'all_scores': {}}
            
        except Exception:
            return {'predicted_type': 'text', 'confidence': 0.3, 'all_scores': {}}
    
    def _fallback_analysis(self, text: str, language_code: str = None) -> Dict[str, Any]:
        """Complete fallback analysis when AI models are not available"""
        return {
            'timestamp': datetime.now().isoformat(),
            'text_length': len(text),
            'word_count': len(text.split()),
            'language_detected': language_code or 'unknown',
            'sentiment': self._fallback_sentiment_analysis(text),
            'content_type_prediction': self._fallback_content_type_prediction(text),
            'key_phrases': self._extract_key_phrases(text),
            'readability_score': self._calculate_readability(text),
            'cultural_indicators': self._detect_cultural_indicators(text, language_code),
            'analysis_method': 'fallback'
        }
    
    def translate_text(self, text: str, source_lang: str, target_lang: str) -> str:
        """Translate text using Hugging Face models (placeholder for future implementation)"""
        # This is a placeholder for translation functionality
        # In a real implementation, you would use models like:
        # - Helsinki-NLP/opus-mt-{src}-{tgt}
        # - facebook/nllb-200-distilled-600M
        
        self.logger.info(f"Translation requested: {source_lang} -> {target_lang}")
        return f"[Translation placeholder: {text[:50]}...]"
    
    def summarize_text(self, text: str, max_length: int = 150) -> str:
        """Summarize text using Hugging Face models (placeholder for future implementation)"""
        # This is a placeholder for summarization functionality
        # In a real implementation, you would use models like:
        # - facebook/bart-large-cnn
        # - t5-small
        
        if len(text) <= max_length:
            return text
        
        # Simple truncation as fallback
        return text[:max_length] + "..."
