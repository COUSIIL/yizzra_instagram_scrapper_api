"""
Instagram Reels Scraper - Main Streamlit Application
Clean, modern interface for scraping and analyzing Instagram Reels data.
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import json

# Import our custom modules
from scraper import scrape_instagram_reels, classify_reel_content
from data_processor import process_reel_data, filter_reels_by_engagement, get_top_performing_reels, calculate_engagement_statistics
from visualizer import create_engagement_chart, create_content_breakdown, create_trend_analysis
from export_manager import export_dataframe, create_download_button, export_manager

# Page configuration
st.set_page_config(
    page_title="Instagram Reels Scraper",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'theme' not in st.session_state:
    st.session_state.theme = "light"

if 'scraping_results' not in st.session_state:
    st.session_state.scraping_results = None

if 'filtered_data' not in st.session_state:
    st.session_state.filtered_data = None

if 'scraping_in_progress' not in st.session_state:
    st.session_state.scraping_in_progress = False

# Theme configuration
def get_theme_colors():
    """Get color palette based on current theme."""
    if st.session_state.theme == "dark":
        return {
            'primary': '#FF8A8A',
            'secondary': '#718096',
            'background': '#1A202C',
            'surface': '#2D3748',
            'text': '#E2E8F0',
            'grid': '#4A5568',
            'success': '#68D391',
            'warning': '#FBB6CE'
        }
    else:
        return {
            'primary': '#FF6B6B',
            'secondary': '#718096',
            'background': '#FFFFFF',
            'surface': '#F7FAFC',
            'text': '#2D3748',
            'grid': '#E2E8F0',
            'success': '#38A169',
            'warning': '#ED8936'
        }

# Custom CSS for theming
def apply_custom_css():
    """Apply custom CSS for consistent theming."""
    colors = get_theme_colors()
    
    st.markdown(f"""
    <style>
    /* Main theme styles */
    .stApp {{
        background-color: {colors['background']};
        color: {colors['text']};
    }}
    
    /* Header styles */
    .main-header {{
        background: linear-gradient(135deg, {colors['primary']} 0%, {colors['secondary']} 100%);
        padding: 2rem;
        border-radius: 1rem;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }}
    
    /* Card styles */
    .metric-card {{
        background: {colors['surface']};
        padding: 1.5rem;
        border-radius: 0.75rem;
        border: 1px solid {colors['grid']};
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }}
    
    /* Button styles */
    .stButton > button {{
        background-color: {colors['primary']};
        color: white;
        border: none;
        border-radius: 0.5rem;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }}
    
    .stButton > button:hover {{
        background-color: {colors['primary']};
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }}
    
    /* Input styles */
    .stTextInput > div > div > input {{
        background-color: {colors['surface']};
        color: {colors['text']};
        border: 1px solid {colors['grid']};
        border-radius: 0.5rem;
    }}
    
    /* Progress bar */
    .stProgress > div > div > div {{
        background-color: {colors['primary']};
    }}
    
    /* DataFrame styles */
    .dataframe {{
        background-color: {colors['surface']};
        color: {colors['text']};
    }}
    
    /* Sidebar styles */
    .css-1d391kg {{
        background-color: {colors['surface']};
    }}
    
    /* Theme toggle button */
    .theme-toggle {{
        position: fixed;
        top: 1rem;
        right: 1rem;
        z-index: 1000;
        background: {colors['surface']};
        border: 1px solid {colors['grid']};
        border-radius: 50%;
        width: 3rem;
        height: 3rem;
        display: flex;
            align-items: center;
        justify-content: center;
        cursor: pointer;
        font-size: 1.5rem;
    }}
    </style>
    """, unsafe_allow_html=True)

# Theme toggle function
def toggle_theme():
    """Toggle between light and dark theme."""
    st.session_state.theme = "dark" if st.session_state.theme == "light" else "light"

# Main application
def main():
    """Main application logic."""
    
    # Apply custom CSS
    apply_custom_css()
    
    # Theme toggle button
    theme_emoji = "🌙" if st.session_state.theme == "light" else "☀️"
    if st.button(f"{theme_emoji}", key="theme_toggle", help="Toggle theme"):
        toggle_theme()
        st.rerun()
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>📱 Instagram Reels Scraper</h1>
        <p>Discover and analyze trending Instagram Reels content with advanced filtering and analytics</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar for configuration
    with st.sidebar:
        st.markdown("## ⚙️ Configuration")
        
        # Keyword input
        keyword = st.text_input(
            "🔍 Search Keyword",
            placeholder="Enter keyword (e.g., fashion, makeup, tech)",
            help="Enter a keyword to search for related Instagram Reels"
        )
        
        # Advanced options
        with st.expander("🎯 Advanced Options"):
            limit = st.slider(
                "Number of Reels to Scrape",
                min_value=10,
                max_value=200,
                value=50,
                step=10,
                help="Maximum number of reels to analyze"
            )
            
            filter_promotional = st.checkbox(
                "Focus on Promotional Content",
                help="Only show reels with promotional content"
            )
            
            min_engagement = st.slider(
                "Minimum Engagement Rate (%)",
                min_value=0.0,
                max_value=20.0,
                value=0.0,
                step=0.5,
                help="Filter reels by minimum engagement rate"
            )
            
            min_likes = st.number_input(
                "Minimum Likes",
                min_value=0,
                max_value=100000,
                value=0,
                step=100,
                help="Filter reels by minimum like count"
            )
            
            min_views = st.number_input(
                "Minimum Views",
                min_value=0,
                max_value=1000000,
                value=0,
                step=1000,
                help="Filter reels by minimum view count"
            )
        
        # Scraping button
        scrape_button = st.button(
            "🚀 Start Scraping",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.scraping_in_progress or not keyword
        )
    
    # Main content area
    if scrape_button and keyword:
        # Initialize scraping
        st.session_state.scraping_in_progress = True
        st.session_state.scraping_results = None
        st.session_state.filtered_data = None
        
        # Progress container
        progress_container = st.container()
        with progress_container:
            st.markdown("### 🔍 Scraping Progress")
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            # Simulate scraping progress
            for i in range(1, 6):
                progress_bar.progress(i * 20)
                status_text.text(f"Searching Instagram for '{keyword}'... Step {i}/5")
                time.sleep(0.5)
            
            # Perform actual scraping
            try:
                status_text.text("🔄 Extracting reel data...")
                results = scrape_instagram_reels(
                    keyword=keyword,
                    limit=limit,
                    filter_promotional=filter_promotional
                )
                
                if results:
                    # Process the data
                    status_text.text("📊 Processing and analyzing data...")
                    df = process_reel_data(results)
                    
                    # Apply filters
                    if min_engagement > 0 or min_likes > 0 or min_views > 0:
                        df = filter_reels_by_engagement(df, min_likes, min_views, min_engagement)
                    
                    st.session_state.scraping_results = df
                    st.session_state.filtered_data = df
                    
                    status_text.text("✅ Scraping completed successfully!")
                    progress_bar.progress(100)
                    
                else:
                    st.error("❌ No results found. Try a different keyword or adjust filters.")
                    status_text.text("❌ No data found")
                    
            except Exception as e:
                st.error(f"❌ Error during scraping: {str(e)}")
                status_text.text("❌ Scraping failed")
            
            finally:
                st.session_state.scraping_in_progress = False
                time.sleep(2)
                progress_container.empty()
    
    # Display results
    if st.session_state.scraping_results is not None:
        df = st.session_state.scraping_results
        
        if not df.empty:
            # Summary statistics
            stats = calculate_engagement_statistics(df)
            
            # Metrics display
            st.markdown("### 📊 Summary Statistics")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Reels", f"{stats.get('total_reels', 0)}")
            with col2:
                st.metric("Promotional Content", f"{stats.get('promotional_reels', 0)}")
            with col3:
                st.metric("Avg Engagement", f"{stats.get('avg_engagement_rate', 0):.2f}%")
            with col4:
                st.metric("Avg Likes", f"{stats.get('avg_likes', 0):.0f}")
            
            # Filters and search
            st.markdown("### 🔍 Filter & Search Results")
            
            filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)
            
            with filter_col1:
                content_filter = st.selectbox(
                    "Content Type",
                    ["All", "Promotional Only", "Organic Only"],
                    help="Filter by content type"
                )
            
            with filter_col2:
                search_text = st.text_input(
                    "Search in Results",
                    placeholder="Search captions, usernames...",
                    help="Search within the scraped results"
                )
            
            with filter_col3:
                sort_by = st.selectbox(
                    "Sort By",
                    ["Engagement Rate", "Likes", "Views", "Date"],
                    help="Sort the results"
                )
            
            with filter_col4:
                top_n = st.slider("Show Top", 5, 50, 20, help="Number of results to display")
            
            # Apply filters
            filtered_df = df.copy()
            
            # Content type filter
            if content_filter == "Promotional Only":
                filtered_df = filtered_df[filtered_df['is_promotional'] == True]
            elif content_filter == "Organic Only":
                filtered_df = filtered_df[filtered_df['is_promotional'] == False]
            
            # Search filter
            if search_text:
                mask = (
                    filtered_df['caption'].str.contains(search_text, case=False, na=False) |
                    filtered_df['username'].str.contains(search_text, case=False, na=False) |
                    filtered_df['hashtags'].str.contains(search_text, case=False, na=False)
                )
                filtered_df = filtered_df[mask]
            
            # Sort results
            sort_mapping = {
                "Engagement Rate": "engagement_rate",
                "Likes": "likes_count",
                "Views": "views_count",
                "Date": "upload_date"
            }
            
            if sort_by in sort_mapping:
                sort_column = sort_mapping[sort_by]
                ascending = False if sort_column != "upload_date" else True
                filtered_df = filtered_df.sort_values(sort_column, ascending=ascending)
            
            # Limit results
            display_df = filtered_df.head(top_n)
            st.session_state.filtered_data = filtered_df
            
            # Results table
            st.markdown("### 📋 Scraped Results")
            
            # Prepare display dataframe
            display_columns = ['username', 'caption', 'likes_count', 'views_count', 
                             'engagement_rate', 'is_promotional', 'upload_date']
            
            display_data = display_df[display_columns].copy()
            display_data['upload_date'] = display_data['upload_date'].dt.strftime('%Y-%m-%d')
            display_data['engagement_rate'] = display_data['engagement_rate'].round(2)
            display_data['is_promotional'] = display_data['is_promotional'].map({True: '✅', False: '❌'})
            
            st.dataframe(
                display_data,
                use_container_width=True,
                height=400,
                column_config={
                    "username": "Username",
                    "caption": "Caption",
                    "likes_count": "Likes",
                    "views_count": "Views",
                    "engagement_rate": "Engagement %",
                    "is_promotional": "Promo",
                    "upload_date": "Date"
                }
            )
            
            # Analytics and Visualizations
            if len(display_df) > 0:
                st.markdown("### 📈 Analytics & Visualizations")
                
                # Chart tabs
                chart_tab1, chart_tab2, chart_tab3 = st.tabs([
                    "🎯 Engagement Analysis", 
                    "📊 Content Breakdown", 
                    "📈 Trend Analysis"
                ])
                
                with chart_tab1:
                    if len(display_df) > 1:
                        engagement_chart = create_engagement_chart(
                            display_df, 
                            theme=st.session_state.theme, 
                            top_n=min(15, len(display_df))
                        )
                        st.plotly_chart(engagement_chart, use_container_width=True)
                    else:
                        st.info("Need at least 2 reels to show engagement analysis")
                
                with chart_tab2:
                    if len(display_df) > 0:
                        breakdown_chart = create_content_breakdown(
                            display_df, 
                            theme=st.session_state.theme
                        )
                        st.plotly_chart(breakdown_chart, use_container_width=True)
                
                with chart_tab3:
                    if len(display_df) > 1:
                        trend_chart = create_trend_analysis(
                            display_df, 
                            theme=st.session_state.theme
                        )
                        st.plotly_chart(trend_chart, use_container_width=True)
                    else:
                        st.info("Need at least 2 reels to show trend analysis")
            
            # Export options
            st.markdown("### 💾 Export Data")
            
            export_col1, export_col2, export_col3 = st.columns(3)
            
            with export_col1:
                if st.button("📊 Export as CSV", use_container_width=True):
                    try:
                        filepath = export_dataframe(
                            st.session_state.filtered_data, 
                            format_type='csv'
                        )
                        st.success(f"✅ CSV exported successfully!")
                        create_download_button(filepath, "CSV File")
                    except Exception as e:
                        st.error(f"❌ Export failed: {str(e)}")
            
            with export_col2:
                if st.button("📈 Export as Excel", use_container_width=True):
                    try:
                        filepath = export_dataframe(
                            st.session_state.filtered_data, 
                            format_type='excel',
                            stats=stats
                        )
                        st.success(f"✅ Excel exported successfully!")
                        create_download_button(filepath, "Excel File")
                    except Exception as e:
                        st.error(f"❌ Export failed: {str(e)}")
            
            with export_col3:
                if st.button("📋 Export Report", use_container_width=True):
                    try:
                        search_params = {
                            'keyword': keyword,
                            'limit': limit,
                            'filter_promotional': filter_promotional
                        }
                        filepath = export_manager.export_summary_report(
                            st.session_state.filtered_data, 
                            stats, 
                            search_params
                        )
                        st.success(f"✅ Report exported successfully!")
                        create_download_button(filepath, "Analysis Report")
                    except Exception as e:
                        st.error(f"❌ Export failed: {str(e)}")
        
        else:
            st.warning("⚠️ No data matches the current filters. Try adjusting your search criteria.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #718096; padding: 2rem;'>
        <p><strong>Instagram Reels Scraper</strong> - Ethical data collection for research and analysis</p>
        <p style='font-size: 0.9rem;'>This tool only collects publicly available data and respects user privacy</p>
    </div>
    """, unsafe_allow_html=True)

# Run the application
if __name__ == "__main__":
    main()