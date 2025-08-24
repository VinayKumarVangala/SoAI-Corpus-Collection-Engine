import streamlit as st
import os
import json
from datetime import datetime
from utils.database import DatabaseManager
from utils.ai_processor import AIProcessor
from utils.language_utils import LanguageUtils
from utils.file_utils import FileUtils

# Page configuration
st.set_page_config(
    page_title="Corpus Collection Engine",
    page_icon="🌏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize utilities
@st.cache_resource
def init_utilities():
    """Initialize all utility classes with caching for performance"""
    db_manager = DatabaseManager()
    ai_processor = AIProcessor()
    language_utils = LanguageUtils()
    file_utils = FileUtils()
    return db_manager, ai_processor, language_utils, file_utils

def main():
    """Main application function"""
    # Initialize utilities
    db_manager, ai_processor, language_utils, file_utils = init_utilities()
    
    # Sidebar for language selection and navigation
    with st.sidebar:
        st.title("🌏 Corpus Engine")
        
        # Language selection
        selected_language = st.selectbox(
            "🌐 Select Language / भाषा चुनें",
            options=language_utils.get_supported_languages(),
            format_func=lambda x: x['display_name']
        )
        
        st.markdown("---")
        
        # Navigation
        page = st.radio(
            "📱 Navigation",
            ["🏠 Home", "📝 Contribute", "📊 Dashboard", "ℹ️ About"]
        )
    
    # Set language context
    language_utils.set_current_language(selected_language['code'])
    
    # Page routing
    if page == "🏠 Home":
        show_home_page(language_utils, db_manager)
    elif page == "📝 Contribute":
        show_contribute_page(language_utils, db_manager, ai_processor, file_utils)
    elif page == "📊 Dashboard":
        show_dashboard_page(language_utils, db_manager)
    elif page == "ℹ️ About":
        show_about_page(language_utils)

def show_home_page(language_utils, db_manager):
    """Display the home page with welcome message and stats"""
    st.title(language_utils.get_text("welcome_title"))
    
    # Hero section
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(language_utils.get_text("hero_description"))
        
        # Quick stats
        stats = db_manager.get_quick_stats()
        col_a, col_b, col_c = st.columns(3)
        
        with col_a:
            st.metric(
                language_utils.get_text("total_contributions"),
                stats['total_contributions']
            )
        
        with col_b:
            st.metric(
                language_utils.get_text("languages_collected"),
                stats['languages_collected']
            )
        
        with col_c:
            st.metric(
                language_utils.get_text("today_contributions"),
                stats['today_contributions']
            )
    
    with col2:
        st.image("https://via.placeholder.com/300x200?text=Corpus+Engine", 
                caption=language_utils.get_text("app_illustration"))
    
    # Recent contributions
    st.subheader(language_utils.get_text("recent_contributions"))
    recent_contributions = db_manager.get_recent_contributions(limit=5)
    
    if recent_contributions:
        for contribution in recent_contributions:
            with st.expander(f"{contribution['title']} - {contribution['language']}"):
                st.write(contribution['content'])
                if contribution.get('image_path'):
                    st.image(contribution['image_path'], width=200)
    else:
        st.info(language_utils.get_text("no_contributions_yet"))

def show_contribute_page(language_utils, db_manager, ai_processor, file_utils):
    """Display the contribution form page"""
    st.title(language_utils.get_text("contribute_title"))
    
    # Contribution form
    with st.form("contribution_form"):
        st.subheader(language_utils.get_text("share_your_knowledge"))
        
        # Content type selection
        content_type = st.selectbox(
            language_utils.get_text("content_type_label"),
            options=language_utils.get_content_types(),
            format_func=lambda x: x['display_name']
        )
        
        # Title input
        title = st.text_input(
            language_utils.get_text("title_label"),
            placeholder=language_utils.get_text("title_placeholder")
        )
        
        # Content input
        content = st.text_area(
            language_utils.get_text("content_label"),
            placeholder=language_utils.get_text("content_placeholder"),
            height=150
        )
        
        # Language selection for content
        content_language = st.selectbox(
            language_utils.get_text("content_language_label"),
            options=language_utils.get_supported_languages(),
            format_func=lambda x: x['display_name']
        )
        
        # Tags input
        tags = st.text_input(
            language_utils.get_text("tags_label"),
            placeholder=language_utils.get_text("tags_placeholder")
        )
        
        # Image upload
        uploaded_image = st.file_uploader(
            language_utils.get_text("image_upload_label"),
            type=['png', 'jpg', 'jpeg'],
            help=language_utils.get_text("image_upload_help")
        )
        
        # Submit button
        submitted = st.form_submit_button(
            language_utils.get_text("submit_button"),
            type="primary"
        )
        
        if submitted:
            if not title or not content:
                st.error(language_utils.get_text("required_fields_error"))
                return
            
            # Process the contribution
            try:
                # Save image if uploaded
                image_path = None
                if uploaded_image:
                    image_path = file_utils.save_uploaded_image(uploaded_image)
                
                # AI processing
                ai_analysis = ai_processor.analyze_text(content, content_language['code'])
                
                # Save to database
                contribution_id = db_manager.save_contribution({
                    'title': title,
                    'content': content,
                    'content_type': content_type['code'],
                    'language': content_language['code'],
                    'tags': tags.split(',') if tags else [],
                    'image_path': image_path,
                    'ai_analysis': ai_analysis,
                    'timestamp': datetime.now().isoformat()
                })
                
                st.success(language_utils.get_text("contribution_success"))
                st.balloons()
                
                # Show AI analysis
                if ai_analysis:
                    with st.expander(language_utils.get_text("ai_analysis_title")):
                        st.json(ai_analysis)
                
            except Exception as e:
                st.error(f"{language_utils.get_text('contribution_error')}: {str(e)}")

def show_dashboard_page(language_utils, db_manager):
    """Display the dashboard with statistics and analytics"""
    st.title(language_utils.get_text("dashboard_title"))
    
    # Overall statistics
    stats = db_manager.get_detailed_stats()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            language_utils.get_text("total_contributions"),
            stats['total_contributions']
        )
    
    with col2:
        st.metric(
            language_utils.get_text("unique_languages"),
            stats['unique_languages']
        )
    
    with col3:
        st.metric(
            language_utils.get_text("content_types"),
            stats['content_types']
        )
    
    with col4:
        st.metric(
            language_utils.get_text("with_images"),
            stats['with_images']
        )
    
    # Language distribution
    st.subheader(language_utils.get_text("language_distribution"))
    language_stats = db_manager.get_language_stats()
    
    if language_stats:
        # Create a simple bar chart
        languages = [item['language'] for item in language_stats]
        counts = [item['count'] for item in language_stats]
        
        st.bar_chart(dict(zip(languages, counts)))
    
    # Content type distribution
    st.subheader(language_utils.get_text("content_type_distribution"))
    content_stats = db_manager.get_content_type_stats()
    
    if content_stats:
        for content_type in content_stats:
            st.write(f"{content_type['type']}: {content_type['count']} contributions")
    
    # Recent activity
    st.subheader(language_utils.get_text("recent_activity"))
    recent_activity = db_manager.get_recent_activity(limit=10)
    
    if recent_activity:
        for activity in recent_activity:
            st.write(f"📝 {activity['title']} ({activity['language']}) - {activity['timestamp']}")

def show_about_page(language_utils):
    """Display the about page with project information"""
    st.title(language_utils.get_text("about_title"))
    
    st.markdown(language_utils.get_text("about_description"))
    
    # Features
    st.subheader(language_utils.get_text("features_title"))
    features = language_utils.get_text("features_list")
    for feature in features:
        st.write(f"✅ {feature}")
    
    # Technology stack
    st.subheader(language_utils.get_text("tech_stack_title"))
    tech_stack = language_utils.get_text("tech_stack_list")
    for tech in tech_stack:
        st.write(f"🔧 {tech}")
    
    # Contact information
    st.subheader(language_utils.get_text("contact_title"))
    st.write(language_utils.get_text("contact_info"))

if __name__ == "__main__":
    main()
