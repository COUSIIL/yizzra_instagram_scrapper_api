"""
Instagram Reels Scraper - Data Processing Module
Handles data analysis, filtering, and DataFrame operations.
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime, timedelta
import re
from scipy import stats

class ReelDataProcessor:
    """
    Process and analyze Instagram Reels data with advanced filtering and analytics.
    """
    
    def __init__(self):
        self.df = None
        self.original_df = None
    
    def create_dataframe(self, reel_data: List[Dict[str, Any]]) -> pd.DataFrame:
        """
        Convert raw reel data into a structured pandas DataFrame.
        """
        if not reel_data:
            return pd.DataFrame()
        
        # Normalize the data into a flat structure
        records = []
        for reel in reel_data:
            record = {
                'video_url': reel.get('video_url', ''),
                'caption': reel.get('caption', ''),
                'username': reel.get('username', ''),
                'likes_count': reel.get('likes_count', 0),
                'views_count': reel.get('views_count', 0),
                'upload_date': reel.get('upload_date', datetime.now()),
                'is_promotional': reel.get('is_promotional', False),
                'thumbnail_url': reel.get('thumbnail_url', ''),
                'duration': reel.get('duration', 0),
                'hashtags': ', '.join(reel.get('hashtags', [])),
                'engagement_rate': 0.0  # Will be calculated
            }
            records.append(record)
        
        self.df = pd.DataFrame(records)
        self.original_df = self.df.copy()
        
        # Calculate engagement rates
        self._calculate_engagement_metrics()
        
        # Convert data types
        self._convert_data_types()
        
        return self.df
    
    def _calculate_engagement_metrics(self):
        """Calculate engagement rates and other metrics."""
        if self.df.empty:
            return
        
        # Calculate engagement rate (likes + comments) / views
        # Using likes as proxy since comments data isn't available
        self.df['engagement_rate'] = (self.df['likes_count'] / 
                                     (self.df['views_count'] + 1) * 100).round(2)
        
        # Calculate like-to-view ratio
        self.df['like_view_ratio'] = (self.df['likes_count'] / 
                                     (self.df['views_count'] + 1)).round(4)
        
        # Add engagement tier classification
        self.df['engagement_tier'] = pd.cut(
            self.df['engagement_rate'], 
            bins=[0, 1, 3, 6, float('inf')], 
            labels=['Low', 'Medium', 'High', 'Viral'],
            include_lowest=True
        )
    
    def _convert_data_types(self):
        """Ensure proper data types for all columns."""
        if self.df.empty:
            return
        
        # Convert numeric columns
        numeric_cols = ['likes_count', 'views_count', 'duration']
        for col in numeric_cols:
            self.df[col] = pd.to_numeric(self.df[col], errors='coerce').fillna(0).astype(int)
        
        # Ensure upload_date is datetime
        self.df['upload_date'] = pd.to_datetime(self.df['upload_date'], errors='coerce')
        
        # Fill NaN dates with current date
        self.df['upload_date'] = self.df['upload_date'].fillna(datetime.now())
        
        # Convert boolean columns
        self.df['is_promotional'] = self.df['is_promotional'].astype(bool)
    
    def filter_by_engagement(self, min_likes: int = 0, min_views: int = 0, 
                           min_engagement_rate: float = 0.0) -> pd.DataFrame:
        """
        Filter reels by engagement metrics.
        """
        if self.df.empty:
            return self.df
        
        filtered_df = self.df[
            (self.df['likes_count'] >= min_likes) &
            (self.df['views_count'] >= min_views) &
            (self.df['engagement_rate'] >= min_engagement_rate)
        ].copy()
        
        return filtered_df
    
    def filter_by_date(self, start_date: Optional[datetime] = None, 
                      end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        Filter reels by upload date range.
        """
        if self.df.empty:
            return self.df
        
        filtered_df = self.df.copy()
        
        if start_date:
            filtered_df = filtered_df[filtered_df['upload_date'] >= start_date]
        
        if end_date:
            filtered_df = filtered_df[filtered_df['upload_date'] <= end_date]
        
        return filtered_df
    
    def filter_by_content_type(self, promotional_only: bool = False, 
                              organic_only: bool = False) -> pd.DataFrame:
        """
        Filter reels by content type (promotional vs organic).
        """
        if self.df.empty:
            return self.df
        
        if promotional_only:
            return self.df[self.df['is_promotional'] == True].copy()
        elif organic_only:
            return self.df[self.df['is_promotional'] == False].copy()
        
        return self.df.copy()
    
    def search_within_results(self, search_term: str) -> pd.DataFrame:
        """
        Search for specific text within captions and usernames.
        """
        if self.df.empty or not search_term:
            return self.df
        
        search_term = search_term.lower()
        
        filtered_df = self.df[
            self.df['caption'].str.lower().str.contains(search_term, na=False) |
            self.df['username'].str.lower().str.contains(search_term, na=False) |
            self.df['hashtags'].str.lower().str.contains(search_term, na=False)
        ].copy()
        
        return filtered_df
    
    def get_top_performers(self, top_n: int = 10, 
                          metric: str = 'engagement_rate') -> pd.DataFrame:
        """
        Get top performing reels based on specified metric.
        """
        if self.df.empty:
            return self.df
        
        valid_metrics = ['likes_count', 'views_count', 'engagement_rate', 'like_view_ratio']
        if metric not in valid_metrics:
            metric = 'engagement_rate'
        
        top_df = self.df.nlargest(top_n, metric).copy()
        return top_df
    
    def get_engagement_statistics(self) -> Dict[str, Any]:
        """
        Calculate comprehensive engagement statistics.
        """
        if self.df.empty:
            return {}
        
        stats = {
            'total_reels': len(self.df),
            'promotional_reels': len(self.df[self.df['is_promotional'] == True]),
            'avg_likes': self.df['likes_count'].mean(),
            'avg_views': self.df['views_count'].mean(),
            'avg_engagement_rate': self.df['engagement_rate'].mean(),
            'total_hashtags': self.df['hashtags'].str.count(',') + 1,
            'top_hashtags': self._get_top_hashtags(),
            'engagement_distribution': self._get_engagement_distribution(),
            'date_range': {
                'earliest': self.df['upload_date'].min(),
                'latest': self.df['upload_date'].max()
            }
        }
        
        return stats
    
    def _get_top_hashtags(self, top_n: int = 10) -> List[Tuple[str, int]]:
        """Extract and count most used hashtags."""
        all_hashtags = []
        for hashtags_str in self.df['hashtags'].dropna():
            hashtags = [tag.strip() for tag in hashtags_str.split(',') if tag.strip()]
            all_hashtags.extend(hashtags)
        
        hashtag_counts = pd.Series(all_hashtags).value_counts()
        return list(hashtag_counts.head(top_n).items())
    
    def _get_engagement_distribution(self) -> Dict[str, int]:
        """Get distribution of engagement tiers."""
        if 'engagement_tier' not in self.df.columns:
            return {}
        
        distribution = self.df['engagement_tier'].value_counts().to_dict()
        return distribution
    
    def get_trend_analysis(self) -> pd.DataFrame:
        """
        Analyze trends over time.
        """
        if self.df.empty:
            return pd.DataFrame()
        
        # Group by date and calculate daily metrics
        daily_stats = self.df.groupby(self.df['upload_date'].dt.date).agg({
            'likes_count': ['mean', 'sum', 'count'],
            'views_count': ['mean', 'sum'],
            'engagement_rate': 'mean',
            'is_promotional': lambda x: (x == True).sum()
        }).round(2)
        
        # Flatten column names
        daily_stats.columns = ['_'.join(col).strip() for col in daily_stats.columns]
        daily_stats.reset_index(inplace=True)
        
        return daily_stats
    
    def get_user_analytics(self) -> pd.DataFrame:
        """
        Analyze user performance metrics.
        """
        if self.df.empty:
            return pd.DataFrame()
        
        user_stats = self.df.groupby('username').agg({
            'likes_count': ['mean', 'sum', 'count'],
            'views_count': ['mean', 'sum'],
            'engagement_rate': 'mean',
            'is_promotional': lambda x: (x == True).sum(),
            'upload_date': ['min', 'max']
        }).round(2)
        
        # Flatten column names
        user_stats.columns = ['_'.join(col).strip() for col in user_stats.columns]
        user_stats.reset_index(inplace=True)
        
        # Add derived metrics
        user_stats['total_posts'] = user_stats['likes_count_count']
        user_stats['promotional_ratio'] = (user_stats['is_promotional_<lambda>'] / 
                                          user_stats['total_posts']).round(3)
        
        # Sort by total engagement
        user_stats = user_stats.sort_values('likes_count_sum', ascending=False)
        
        return user_stats
    
    def reset_filters(self):
        """Reset to original unfiltered data."""
        if self.original_df is not None:
            self.df = self.original_df.copy()
    
    def export_data(self, format_type: str = 'csv', filename: str = None) -> str:
        """
        Export data in specified format.
        """
        if self.df.empty:
            raise ValueError("No data to export")
        
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"instagram_reels_{timestamp}"
        
        if format_type.lower() == 'csv':
            filepath = f"{filename}.csv"
            self.df.to_csv(filepath, index=False)
        elif format_type.lower() == 'excel':
            filepath = f"{filename}.xlsx"
            
            # Create Excel writer with multiple sheets
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                # Main data sheet
                self.df.to_excel(writer, sheet_name='Reels Data', index=False)
                
                # Statistics sheet
                stats = self.get_engagement_statistics()
                stats_df = pd.DataFrame([stats])
                stats_df.to_excel(writer, sheet_name='Statistics', index=False)
                
                # Top performers sheet
                top_performers = self.get_top_performers()
                if not top_performers.empty:
                    top_performers.to_excel(writer, sheet_name='Top Performers', index=False)
                
                # User analytics sheet
                user_analytics = self.get_user_analytics()
                if not user_analytics.empty:
                    user_analytics.to_excel(writer, sheet_name='User Analytics', index=False)
        else:
            raise ValueError(f"Unsupported format: {format_type}")
        
        return filepath

# Global processor instance
processor = ReelDataProcessor()

def process_reel_data(reel_data: List[Dict[str, Any]]) -> pd.DataFrame:
    """
    Process raw reel data into structured DataFrame.
    """
    return processor.create_dataframe(reel_data)

def filter_reels_by_engagement(df: pd.DataFrame, min_likes: int = 0, 
                              min_views: int = 0, min_engagement_rate: float = 0.0) -> pd.DataFrame:
    """
    Filter reels by engagement metrics.
    """
    processor.df = df
    return processor.filter_by_engagement(min_likes, min_views, min_engagement_rate)

def get_top_performing_reels(df: pd.DataFrame, top_n: int = 10, 
                           metric: str = 'engagement_rate') -> pd.DataFrame:
    """
    Get top performing reels.
    """
    processor.df = df
    return processor.get_top_performers(top_n, metric)

def calculate_engagement_statistics(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Calculate comprehensive engagement statistics.
    """
    processor.df = df
    return processor.get_engagement_statistics()