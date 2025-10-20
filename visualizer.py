"""
Instagram Reels Scraper - Data Visualization Module
Creates interactive charts and visualizations using Plotly and custom components.
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
import streamlit as st
from datetime import datetime

class ReelVisualizer:
    """
    Create interactive visualizations for Instagram Reels data.
    """
    
    def __init__(self, theme: str = "light"):
        self.theme = theme
        self.color_palette = self._get_color_palette()
        self.template = self._get_plotly_template()
    
    def _get_color_palette(self) -> Dict[str, str]:
        """Get color palette based on current theme."""
        if self.theme == "dark":
            return {
                'primary': '#FF8A8A',
                'secondary': '#718096',
                'background': '#1A202C',
                'surface': '#2D3748',
                'text': '#E2E8F0',
                'grid': '#4A5568'
            }
        else:
            return {
                'primary': '#FF6B6B',
                'secondary': '#718096',
                'background': '#FFFFFF',
                'surface': '#F7FAFC',
                'text': '#2D3748',
                'grid': '#E2E8F0'
            }
    
    def _get_plotly_template(self) -> str:
        """Get Plotly template for consistent styling."""
        return "plotly_dark" if self.theme == "dark" else "plotly_white"
    
    def create_engagement_chart(self, df: pd.DataFrame, top_n: int = 15) -> go.Figure:
        """
        Create horizontal bar chart showing top reels by engagement rate.
        """
        if df.empty:
            return go.Figure()
        
        # Get top performers
        top_reels = df.nlargest(top_n, 'engagement_rate')
        
        # Create hover text with additional info
        hover_text = [
            f"Username: {row['username']}<br>"
            f"Likes: {row['likes_count']:,}<br>"
            f"Views: {row['views_count']:,}<br>"
            f"Engagement Rate: {row['engagement_rate']:.2f}%<br>"
            f"Promotional: {'Yes' if row['is_promotional'] else 'No'}<br>"
            f"Date: {row['upload_date'].strftime('%Y-%m-%d')}"
            for _, row in top_reels.iterrows()
        ]
        
        fig = go.Figure()
        
        # Add bars with different colors for promotional content
        colors = [self.color_palette['primary'] if promo else '#38A169' 
                 for promo in top_reels['is_promotional']]
        
        fig.add_trace(go.Bar(
            y=[f"Reel {i+1}" for i in range(len(top_reels))],
            x=top_reels['engagement_rate'],
            orientation='h',
            marker=dict(color=colors),
            text=[f"{rate:.1f}%" for rate in top_reels['engagement_rate']],
            textposition='outside',
            hovertemplate='%{hovertext}<extra></extra>',
            hovertext=hover_text,
            name='Engagement Rate'
        ))
        
        fig.update_layout(
            title={
                'text': f'Top {len(top_reels)} Reels by Engagement Rate',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            xaxis_title='Engagement Rate (%)',
            yaxis_title='Reels',
            template=self.template,
            height=max(400, len(top_reels) * 30),
            margin=dict(l=100, r=50, t=80, b=50),
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        # Update axes
        fig.update_xaxis(
            gridcolor=self.color_palette['grid'],
            showgrid=True
        )
        fig.update_yaxis(
            gridcolor=self.color_palette['grid'],
            showgrid=False
        )
        
        return fig
    
    def create_engagement_distribution(self, df: pd.DataFrame) -> go.Figure:
        """
        Create histogram showing engagement rate distribution.
        """
        if df.empty:
            return go.Figure()
        
        # Separate promotional and organic content
        promo_data = df[df['is_promotional'] == True]['engagement_rate']
        organic_data = df[df['is_promotional'] == False]['engagement_rate']
        
        fig = go.Figure()
        
        # Add organic content histogram
        if not organic_data.empty:
            fig.add_trace(go.Histogram(
                x=organic_data,
                name='Organic Content',
                opacity=0.7,
                marker_color='#38A169',
                nbinsx=20
            ))
        
        # Add promotional content histogram
        if not promo_data.empty:
            fig.add_trace(go.Histogram(
                x=promo_data,
                name='Promotional Content',
                opacity=0.7,
                marker_color=self.color_palette['primary'],
                nbinsx=20
            ))
        
        fig.update_layout(
            title={
                'text': 'Engagement Rate Distribution',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            xaxis_title='Engagement Rate (%)',
            yaxis_title='Number of Reels',
            template=self.template,
            height=400,
            barmode='overlay',
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        fig.update_xaxis(gridcolor=self.color_palette['grid'])
        fig.update_yaxis(gridcolor=self.color_palette['grid'])
        
        return fig
    
    def create_trend_analysis(self, df: pd.DataFrame) -> go.Figure:
        """
        Create time series analysis chart.
        """
        if df.empty:
            return go.Figure()
        
        # Group by date
        daily_stats = df.groupby(df['upload_date'].dt.date).agg({
            'likes_count': 'mean',
            'views_count': 'mean',
            'engagement_rate': 'mean',
            'is_promotional': lambda x: (x == True).sum()
        }).reset_index()
        
        fig = make_subplots(
            rows=2, cols=1,
            subplot_titles=('Average Engagement Rate Over Time', 
                          'Content Volume Over Time'),
            vertical_spacing=0.15
        )
        
        # Engagement rate trend
        fig.add_trace(
            go.Scatter(
                x=daily_stats['upload_date'],
                y=daily_stats['engagement_rate'],
                mode='lines+markers',
                name='Avg Engagement Rate',
                line=dict(color=self.color_palette['primary'], width=3),
                marker=dict(size=8)
            ),
            row=1, col=1
        )
        
        # Content volume
        daily_volume = df.groupby(df['upload_date'].dt.date).size().reset_index(name='count')
        fig.add_trace(
            go.Bar(
                x=daily_volume['upload_date'],
                y=daily_volume['count'],
                name='Daily Reels Count',
                marker_color=self.color_palette['secondary']
            ),
            row=2, col=1
        )
        
        fig.update_layout(
            title={
                'text': 'Instagram Reels Trend Analysis',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            template=self.template,
            height=600,
            showlegend=True,
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        # Update axes
        fig.update_xaxes(gridcolor=self.color_palette['grid'])
        fig.update_yaxes(gridcolor=self.color_palette['grid'])
        
        return fig
    
    def create_content_type_breakdown(self, df: pd.DataFrame) -> go.Figure:
        """
        Create pie chart showing promotional vs organic content breakdown.
        """
        if df.empty:
            return go.Figure()
        
        content_counts = df['is_promotional'].value_counts()
        labels = ['Organic Content', 'Promotional Content']
        values = [content_counts.get(False, 0), content_counts.get(True, 0)]
        colors = ['#38A169', self.color_palette['primary']]
        
        fig = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.4,
            marker=dict(colors=colors),
            textinfo='label+percent+value',
            textfont=dict(size=14, color=self.color_palette['text'])
        )])
        
        fig.update_layout(
            title={
                'text': 'Content Type Distribution',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            template=self.template,
            height=400,
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        return fig
    
    def create_user_performance_chart(self, user_stats: pd.DataFrame, top_n: int = 10) -> go.Figure:
        """
        Create chart showing top users by performance metrics.
        """
        if user_stats.empty:
            return go.Figure()
        
        # Get top users by total likes
        top_users = user_stats.head(top_n)
        
        fig = make_subplots(
            rows=1, cols=2,
            subplot_titles=('Total Engagement by User', 'Average Engagement Rate by User'),
            specs=[[{"secondary_y": False}, {"secondary_y": False}]]
        )
        
        # Total likes
        fig.add_trace(
            go.Bar(
                x=top_users['username'],
                y=top_users['likes_count_sum'],
                name='Total Likes',
                marker_color=self.color_palette['primary']
            ),
            row=1, col=1
        )
        
        # Average engagement rate
        fig.add_trace(
            go.Bar(
                x=top_users['username'],
                y=top_users['engagement_rate_mean'],
                name='Avg Engagement Rate',
                marker_color='#38A169'
            ),
            row=1, col=2
        )
        
        fig.update_layout(
            title={
                'text': f'Top {len(top_users)} Users Performance',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            template=self.template,
            height=500,
            showlegend=False,
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        # Update x-axes to rotate labels
        fig.update_xaxes(tickangle=45, gridcolor=self.color_palette['grid'])
        fig.update_yaxes(gridcolor=self.color_palette['grid'])
        
        return fig
    
    def create_hashtag_analysis(self, df: pd.DataFrame, top_n: int = 15) -> go.Figure:
        """
        Create horizontal bar chart of most used hashtags.
        """
        # Extract all hashtags
        all_hashtags = []
        for hashtags_str in df['hashtags'].dropna():
            hashtags = [tag.strip() for tag in hashtags_str.split(',') if tag.strip()]
            all_hashtags.extend(hashtags)
        
        if not all_hashtags:
            return go.Figure()
        
        # Count hashtag usage
        hashtag_counts = pd.Series(all_hashtags).value_counts().head(top_n)
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=hashtag_counts.index,
            x=hashtag_counts.values,
            orientation='h',
            marker_color=self.color_palette['secondary'],
            text=hashtag_counts.values,
            textposition='outside'
        ))
        
        fig.update_layout(
            title={
                'text': f'Top {len(hashtag_counts)} Most Used Hashtags',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            xaxis_title='Usage Count',
            yaxis_title='Hashtags',
            template=self.template,
            height=max(400, len(hashtag_counts) * 25),
            margin=dict(l=150, r=50, t=80, b=50),
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        fig.update_xaxis(gridcolor=self.color_palette['grid'])
        fig.update_yaxis(gridcolor=self.color_palette['grid'])
        
        return fig
    
    def create_engagement_heatmap(self, df: pd.DataFrame) -> go.Figure:
        """
        Create correlation heatmap of engagement metrics.
        """
        if df.empty:
            return go.Figure()
        
        # Select numeric columns for correlation
        numeric_cols = ['likes_count', 'views_count', 'engagement_rate', 'duration']
        correlation_data = df[numeric_cols].corr()
        
        fig = go.Figure(data=go.Heatmap(
            z=correlation_data.values,
            x=correlation_data.columns,
            y=correlation_data.columns,
            colorscale='RdBu',
            zmid=0,
            text=correlation_data.round(3).values,
            texttemplate="%{text}",
            textfont={"size": 12},
            hoverongaps=False
        ))
        
        fig.update_layout(
            title={
                'text': 'Engagement Metrics Correlation Matrix',
                'x': 0.5,
                'font': {'size': 20, 'color': self.color_palette['text']}
            },
            template=self.template,
            height=500,
            plot_bgcolor=self.color_palette['background'],
            paper_bgcolor=self.color_palette['background'],
            font=dict(color=self.color_palette['text'])
        )
        
        return fig

# Global visualizer instance
visualizer = ReelVisualizer()

def create_engagement_chart(df: pd.DataFrame, theme: str = "light", top_n: int = 15) -> go.Figure:
    """Create engagement rate chart."""
    visualizer.theme = theme
    visualizer.color_palette = visualizer._get_color_palette()
    visualizer.template = visualizer._get_plotly_template()
    return visualizer.create_engagement_chart(df, top_n)

def create_content_breakdown(df: pd.DataFrame, theme: str = "light") -> go.Figure:
    """Create content type breakdown chart."""
    visualizer.theme = theme
    visualizer.color_palette = visualizer._get_color_palette()
    visualizer.template = visualizer._get_plotly_template()
    return visualizer.create_content_type_breakdown(df)

def create_trend_analysis(df: pd.DataFrame, theme: str = "light") -> go.Figure:
    """Create trend analysis chart."""
    visualizer.theme = theme
    visualizer.color_palette = visualizer._get_color_palette()
    visualizer.template = visualizer._get_plotly_template()
    return visualizer.create_trend_analysis(df)