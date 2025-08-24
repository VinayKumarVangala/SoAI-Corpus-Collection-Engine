import json
import os
from typing import Dict, List, Any, Optional

class LanguageUtils:
    """Language utilities for multilingual support"""
    
    def __init__(self):
        """Initialize language utilities with supported languages and translations"""
        self.current_language = 'en'
        self.supported_languages = self._get_supported_languages()
        self.translations = self._load_translations()
        self.content_types = self._get_content_types()
    
    def _get_supported_languages(self) -> List[Dict[str, str]]:
        """Get list of supported languages"""
        return [
            {'code': 'en', 'display_name': 'English', 'native_name': 'English', 'flag': '🇺🇸'},
            {'code': 'hi', 'display_name': 'Hindi', 'native_name': 'हिंदी', 'flag': '🇮🇳'},
            {'code': 'te', 'display_name': 'Telugu', 'native_name': 'తెలుగు', 'flag': '🇮🇳'},
            {'code': 'ta', 'display_name': 'Tamil', 'native_name': 'தமிழ்', 'flag': '🇮🇳'},
            {'code': 'bn', 'display_name': 'Bengali', 'native_name': 'বাংলা', 'flag': '🇮🇳'},
            {'code': 'mr', 'display_name': 'Marathi', 'native_name': 'मराठी', 'flag': '🇮🇳'},
            {'code': 'gu', 'display_name': 'Gujarati', 'native_name': 'ગુજરાતી', 'flag': '🇮🇳'},
            {'code': 'kn', 'display_name': 'Kannada', 'native_name': 'ಕನ್ನಡ', 'flag': '🇮🇳'},
            {'code': 'ml', 'display_name': 'Malayalam', 'native_name': 'മലയാളം', 'flag': '🇮🇳'},
            {'code': 'pa', 'display_name': 'Punjabi', 'native_name': 'ਪੰਜਾਬੀ', 'flag': '🇮🇳'}
        ]
    
    def _get_content_types(self) -> List[Dict[str, str]]:
        """Get list of content types"""
        return [
            {'code': 'proverb', 'display_name': 'Proverb / कहावत / నానుడి', 'description': 'Traditional sayings'},
            {'code': 'recipe', 'display_name': 'Recipe / रेसिपी / వంటకం', 'description': 'Traditional recipes'},
            {'code': 'story', 'display_name': 'Story / कहानी / కథ', 'description': 'Folk tales'},
            {'code': 'poem', 'display_name': 'Poem / कविता / పద్యం', 'description': 'Poetry'},
            {'code': 'joke', 'display_name': 'Joke / चुटकुला / జోక్', 'description': 'Humor'},
            {'code': 'cultural', 'display_name': 'Cultural Reference', 'description': 'Cultural practices'},
            {'code': 'historical', 'display_name': 'Historical Fact', 'description': 'Historical facts'},
            {'code': 'personal', 'display_name': 'Personal Experience', 'description': 'Personal stories'}
        ]
    
    def _load_translations(self) -> Dict[str, Dict[str, str]]:
        """Load translations"""
        return {
            'en': {
                'welcome_title': '🌏 Welcome to Corpus Collection Engine',
                'hero_description': 'Preserve and share India\'s rich linguistic and cultural heritage!',
                'app_illustration': 'Corpus Collection Engine',
                'recent_contributions': '📝 Recent Contributions',
                'no_contributions_yet': 'No contributions yet. Be the first to share!',
                'total_contributions': 'Total Contributions',
                'languages_collected': 'Languages Collected',
                'today_contributions': "Today's Contributions",
                'contribute_title': '📝 Contribute to the Corpus',
                'share_your_knowledge': 'Share Your Knowledge',
                'content_type_label': 'Content Type',
                'title_label': 'Title',
                'title_placeholder': 'Enter a descriptive title...',
                'content_label': 'Content',
                'content_placeholder': 'Share your story, proverb, recipe, or cultural content...',
                'content_language_label': 'Content Language',
                'tags_label': 'Tags (comma-separated)',
                'tags_placeholder': 'e.g., food, tradition, festival, wisdom',
                'image_upload_label': 'Upload Image (Optional)',
                'image_upload_help': 'Upload an image related to your content (PNG, JPG)',
                'submit_button': 'Submit Contribution',
                'required_fields_error': 'Please fill in all required fields.',
                'contribution_success': '✅ Contribution submitted successfully!',
                'contribution_error': 'Error submitting contribution',
                'ai_analysis_title': '🤖 AI Analysis',
                'dashboard_title': '📊 Dashboard & Analytics',
                'unique_languages': 'Unique Languages',
                'content_types': 'Content Types',
                'with_images': 'With Images',
                'language_distribution': 'Language Distribution',
                'content_type_distribution': 'Content Type Distribution',
                'recent_activity': 'Recent Activity',
                'about_title': 'ℹ️ About Corpus Collection Engine',
                'about_description': 'Open-source AI-powered application for preserving India\'s linguistic heritage.',
                'features_title': '✨ Key Features',
                'features_list': ['Multilingual support', 'AI analysis', 'Image upload', 'Low-bandwidth optimization'],
                'tech_stack_title': '🔧 Technology Stack',
                'tech_stack_list': ['Streamlit', 'Python', 'SQLite', 'Hugging Face'],
                'contact_title': '📞 Contact & Support',
                'contact_info': 'Visit our repository for questions and contributions.'
            },
            'hi': {
                'welcome_title': '🌏 कॉर्पस संग्रह इंजिन में आपका स्वागत है',
                'hero_description': 'भारत की समृद्ध भाषाई और सांस्कृतिक विरासत को संरक्षित करें!',
                'app_illustration': 'कॉर्पस संग्रह इंजिन',
                'recent_contributions': '📝 हाल के योगदान',
                'no_contributions_yet': 'अभी तक कोई योगदान नहीं। पहले बनें!',
                'total_contributions': 'कुल योगदान',
                'languages_collected': 'एकत्रित भाषाएं',
                'today_contributions': 'आज के योगदान',
                'contribute_title': '📝 कॉर्पस में योगदान करें',
                'share_your_knowledge': 'अपना ज्ञान साझा करें',
                'content_type_label': 'सामग्री का प्रकार',
                'title_label': 'शीर्षक',
                'title_placeholder': 'एक वर्णनात्मक शीर्षक दर्ज करें...',
                'content_label': 'सामग्री',
                'content_placeholder': 'अपनी कहानी, कहावत, व्यंजन साझा करें...',
                'content_language_label': 'सामग्री की भाषा',
                'tags_label': 'टैग (कॉमा से अलग)',
                'tags_placeholder': 'जैसे, भोजन, परंपरा, त्योहार',
                'image_upload_label': 'छवि अपलोड करें (वैकल्पिक)',
                'image_upload_help': 'अपनी सामग्री से संबंधित छवि अपलोड करें',
                'submit_button': 'योगदान सबमिट करें',
                'required_fields_error': 'कृपया सभी आवश्यक फ़ील्ड भरें।',
                'contribution_success': '✅ योगदान सफलतापूर्वक सबमिट किया गया!',
                'contribution_error': 'योगदान सबमिट करने में त्रुटि',
                'ai_analysis_title': '🤖 AI विश्लेषण',
                'dashboard_title': '📊 डैशबोर्ड और विश्लेषण',
                'unique_languages': 'अद्वितीय भाषाएं',
                'content_types': 'सामग्री के प्रकार',
                'with_images': 'छवियों के साथ',
                'language_distribution': 'भाषा वितरण',
                'content_type_distribution': 'सामग्री प्रकार वितरण',
                'recent_activity': 'हाल की गतिविधि',
                'about_title': 'ℹ️ कॉर्पस संग्रह इंजिन के बारे में',
                'about_description': 'भारत की भाषाई विरासत को संरक्षित करने के लिए ओपन-सोर्स AI अनुप्रयोग।',
                'features_title': '✨ मुख्य विशेषताएं',
                'features_list': ['बहुभाषी समर्थन', 'AI विश्लेषण', 'छवि अपलोड', 'कम-बैंडविड्थ'],
                'tech_stack_title': '🔧 तकनीकी स्टैक',
                'tech_stack_list': ['Streamlit', 'Python', 'SQLite', 'Hugging Face'],
                'contact_title': '📞 संपर्क और समर्थन',
                'contact_info': 'प्रश्नों और योगदान के लिए हमारे रिपॉजिटरी पर जाएं।'
            },
            'te': {
                'welcome_title': '🌏 కోర్పస్ సంగ్రహ ఇంజిన్ కు స్వాగతం',
                'hero_description': 'భారత కోర్పస్ సంగ్రహ ఇంజిన్ కు స్వాగతం',
                'app_illustration': 'కోర్పస్ సంగ్రహ ఇంజిన్',
                'recent_contributions': '📝 చివరి యోగదానాలు',
                'no_contributions_yet': 'ఇప్పటికీ యోగదానాలు లేవు. మొదటిగా మీరు చేయండి!',
            },
            'ta': {
                'welcome_title': '🌏 கோர்பஸ் சங்கரி இன்ஜின் கு ஸ்வாக்தம்',
                'hero_description': 'இந்தியா கோர்பஸ் சங்கரி இன்ஜின் கு ஸ்வாக்தம்',
                'app_illustration': 'கோர்பஸ் சங்கரி இன்ஜின்',
                'recent_contributions': '📝 சமீபத்திய பங்களிப்புகள்',
                'no_contributions_yet': 'இப்போதும் பங்களிப்புகள் இல்லை. முதலில் பங்களியுங்கள்!',
            },
            'bn': {
                'welcome_title': '🌏 কোর্পস সংগ্রহ ইঞ্জিনে আপনার স্বাগত',
                'hero_description': 'ভারতের ভাষাবিদ্যা ও সাংস্কৃতিক ধর্মকর্ম রক্ষণ করুন!',
                'app_illustration': 'কোর্পস সংগ্রহ ইঞ্জিন',
                'recent_contributions': '📝 সম্পাদনাগত যোগদান',
                'no_contributions_yet': 'এখনও যোগদান নেই। প্রথম যোগদান করুন!',
            },
            'mr': {
                'welcome_title': '🌏 कॉर्पस संग्रह इंजिन में आपका स्वागत है',
                'hero_description': 'भारत की समृद्ध भाषाई और सांस्कृतिक विरासत को संरक्षित करें!',
                'app_illustration': 'कॉर्पस संग्रह इंजिन',
                'recent_contributions': '📝 हाल के योगदान',
                'no_contributions_yet': 'अभी तक कोई योगदान नहीं। पहले बनें!'
            },
            'gu': {
                'welcome_title': '🌏 કોર્પસ સંગ્રહ ઇન્જિનમાં તમારું સ્વાગત છે',
                'hero_description': 'ભારતની ભાષાવિદ્યા અને સાંસ્કૃતિક ધર્મકર્મનું રક્ષણ કરો!',
                'app_illustration': 'કોર્પસ સંગ્રહ ઇન્જિન',
                'recent_contributions': '📝 તાજેતરના યોગદાનો',
                'no_contributions_yet': 'હજી સુધી યોગદાન નથી. પ્રથમ યોગદાન કરો!',
            },
            'kn': {
                'welcome_title': '🌏 ಕೋರ್ಪಸ್ ಸಂಗ್ರಹ ಇಂಜಿನ್ ಕು ಸ್ವಾಗತ',
                'hero_description': 'ಭಾರತ ಕೋರ್ಪಸ್ ಸಂಗ್ರಹ ಇಂಜಿನ್ ಕು ಸ್ವಾಗತ',
                'app_illustration': 'ಕೋರ್ಪಸ್ ಸಂಗ್ರಹ ಇಂಜಿನ್',
                'recent_contributions': '📝 ಚಿವರಿ ಯೋಗದಾನಗಳು',
                'no_contributions_yet': 'ಇಪ್ಪಟಿಗೆ ಯೋಗದಾನಗಳು ಇಲ್ಲ. ಮೊದಲು ಯೋಗದಾನ ಮಾಡಿ!',
            },
            'ml': {
                'welcome_title': '🌏 കോര്പ്സ് സംഗ്രഹ ഇഞ്ജിന് കു സ്വാഗ്തം',
                'hero_description': 'ഭാരത കോര്പ്സ് സംഗ്രഹ ഇഞ്ജിന് കു സ്വാഗ്തം',
                'app_illustration': 'കോര്പ്സ് സംഗ്രഹ ഇഞ്ജിന്',
                'recent_contributions': '📝 ചിവരി യോഗദാനഗളു',
                'no_contributions_yet': 'ഇപ്പಟിയും യോഗദാനഗളു ലേയു. മൊദലുപെട്ടുക!',
            },
            'pa': {
                'welcome_title': '🌏 ਕੋਰਪਸ ਸਂਗਰਹ ਇੰਜਿਨ ਵਿੱਚ ਤੁਹਾਡਾ ਸਵਾਗਤ ਹੈ',
                'hero_description': 'ਭਾਰਤ ਦੀ ਭਾ਷ਾਵਿਦਯਾ ਅਤੇ ਸਾਂਸਕ੃ਤਿਕ ਧਰਮਕਰਮ ਰੱਕਿਆ ਕਰੋ!',
                'app_illustration': 'ਕੋਰਪਸ ਸਂਗਰਹ ਇੰਜਿਨ',
                'recent_contributions': '📝 ਤਾਜੇ ਤਾਜੇ ਯੋਗਦਾਨਾਂ',
                'no_contributions_yet': 'ਹੁਣੇ ਯੋਗਦਾਨ ਨਹੀਂ ਹੈ। ਪਹਿਲਾਂ ਯੋਗਦਾਨ ਕਰੋ!',
            }
        }
    
    def set_current_language(self, language_code: str):
        """Set the current language for the application"""
        if language_code in [lang['code'] for lang in self.supported_languages]:
            self.current_language = language_code
        else:
            self.current_language = 'en'
    
    def get_text(self, key: str) -> str:
        """Get translated text for the current language"""
        try:
            if self.current_language in self.translations:
                return self.translations[self.current_language].get(key, key)
            else:
                return self.translations['en'].get(key, key)
        except Exception:
            return key
    
    def get_supported_languages(self) -> List[Dict[str, str]]:
        """Get list of supported languages"""
        return self.supported_languages
    
    def get_content_types(self) -> List[Dict[str, str]]:
        """Get list of content types"""
        return self.content_types
    
    def get_language_by_code(self, language_code: str) -> Optional[Dict[str, str]]:
        """Get language information by language code"""
        for language in self.supported_languages:
            if language['code'] == language_code:
                return language
        return None
