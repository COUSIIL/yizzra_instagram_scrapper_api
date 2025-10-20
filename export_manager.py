"""
Instagram Reels Scraper - Export Management Module
Handles data export in multiple formats with proper formatting and validation.
"""

import pandas as pd
import numpy as np
from typing import Dict, Any, List, Optional
import os
from datetime import datetime
import json
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils.dataframe import dataframe_to_rows
import streamlit as st

class ExportManager:
    """
    Manage data export operations in various formats with proper formatting.
    """
    
    def __init__(self):
        self.export_dir = "exports"
        self.ensure_export_directory()
    
    def ensure_export_directory(self):
        """Create export directory if it doesn't exist."""
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)
    
    def generate_filename(self, base_name: str, format_type: str) -> str:
        """Generate timestamped filename."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{base_name}_{timestamp}.{format_type}"
    
    def validate_data(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Validate DataFrame before export.
        """
        validation_results = {
            'is_valid': True,
            'warnings': [],
            'errors': [],
            'data_summary': {}
        }
        
        if df.empty:
            validation_results['is_valid'] = False
            validation_results['errors'].append("DataFrame is empty")
            return validation_results
        
        # Check for required columns
        required_columns = ['video_url', 'username', 'caption', 'likes_count', 'views_count']
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            validation_results['warnings'].append(f"Missing columns: {', '.join(missing_columns)}")
        
        # Data quality checks
        if df['likes_count'].isna().all():
            validation_results['warnings'].append("All like counts are missing")
        
        if df['views_count'].isna().all():
            validation_results['warnings'].append("All view counts are missing")
        
        # Summary statistics
        validation_results['data_summary'] = {
            'total_records': len(df),
            'date_range': {
                'start': df['upload_date'].min() if 'upload_date' in df.columns else None,
                'end': df['upload_date'].max() if 'upload_date' in df.columns else None
            },
            'columns': list(df.columns),
            'memory_usage': df.memory_usage(deep=True).sum()
        }
        
        return validation_results
    
    def export_to_csv(self, df: pd.DataFrame, filename: str = None, 
                     include_index: bool = False) -> str:
        """
        Export DataFrame to CSV format.
        """
        if filename is None:
            filename = self.generate_filename("instagram_reels", "csv")
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            # Prepare data for CSV export
            export_df = df.copy()
            
            # Convert datetime columns to string format
            if 'upload_date' in export_df.columns:
                export_df['upload_date'] = export_df['upload_date'].dt.strftime('%Y-%m-%d %H:%M:%S')
            
            # Handle list columns (like hashtags)
            if 'hashtags' in export_df.columns:
                export_df['hashtags'] = export_df['hashtags'].astype(str)
            
            # Export to CSV
            export_df.to_csv(filepath, index=include_index, encoding='utf-8')
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error exporting to CSV: {str(e)}")
    
    def export_to_excel(self, df: pd.DataFrame, stats: Dict[str, Any] = None,
                       user_analytics: pd.DataFrame = None, 
                       filename: str = None) -> str:
        """
        Export DataFrame to Excel format with multiple sheets and styling.
        """
        if filename is None:
            filename = self.generate_filename("instagram_reels", "xlsx")
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            # Create Excel workbook
            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                
                # Main data sheet
                export_df = df.copy()
                if 'upload_date' in export_df.columns:
                    export_df['upload_date'] = export_df['upload_date'].dt.strftime('%Y-%m-%d %H:%M:%S')
                
                export_df.to_excel(writer, sheet_name='Reels Data', index=False)
                
                # Statistics sheet
                if stats:
                    stats_df = self._create_stats_dataframe(stats)
                    stats_df.to_excel(writer, sheet_name='Statistics', index=False)
                
                # User analytics sheet
                if user_analytics is not None and not user_analytics.empty:
                    user_analytics.to_excel(writer, sheet_name='User Analytics', index=False)
                
                # Summary sheet
                summary_df = self._create_summary_dataframe(df)
                summary_df.to_excel(writer, sheet_name='Summary', index=False)
            
            # Apply styling to Excel file
            self._style_excel_file(filepath)
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error exporting to Excel: {str(e)}")
    
    def _create_stats_dataframe(self, stats: Dict[str, Any]) -> pd.DataFrame:
        """Create statistics DataFrame for Excel export."""
        stats_data = []
        
        # Basic statistics
        stats_data.append(['Total Reels', stats.get('total_reels', 0)])
        stats_data.append(['Promotional Reels', stats.get('promotional_reels', 0)])
        stats_data.append(['Organic Reels', stats.get('total_reels', 0) - stats.get('promotional_reels', 0)])
        stats_data.append(['Average Likes', f"{stats.get('avg_likes', 0):.0f}"])
        stats_data.append(['Average Views', f"{stats.get('avg_views', 0):.0f}"])
        stats_data.append(['Average Engagement Rate', f"{stats.get('avg_engagement_rate', 0):.2f}%"])
        
        # Date range
        date_range = stats.get('date_range', {})
        if date_range.get('earliest') and date_range.get('latest'):
            stats_data.append(['Date Range Start', date_range['earliest'].strftime('%Y-%m-%d')])
            stats_data.append(['Date Range End', date_range['latest'].strftime('%Y-%m-%d')])
        
        # Top hashtags
        top_hashtags = stats.get('top_hashtags', [])
        for i, (hashtag, count) in enumerate(top_hashtags[:5]):
            stats_data.append([f'Top Hashtag {i+1}', f"{hashtag} ({count} uses)"])
        
        return pd.DataFrame(stats_data, columns=['Metric', 'Value'])
    
    def _create_summary_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create summary DataFrame for Excel export."""
        summary_data = []
        
        # Engagement distribution
        if 'engagement_tier' in df.columns:
            tier_counts = df['engagement_tier'].value_counts()
            for tier, count in tier_counts.items():
                summary_data.append([f'Engagement Tier: {tier}', count])
        
        # Promotional content analysis
        promo_counts = df['is_promotional'].value_counts()
        summary_data.append(['Organic Content', promo_counts.get(False, 0)])
        summary_data.append(['Promotional Content', promo_counts.get(True, 0)])
        
        # Performance metrics
        summary_data.append(['Highest Engagement Rate', f"{df['engagement_rate'].max():.2f}%"])
        summary_data.append(['Lowest Engagement Rate', f"{df['engagement_rate'].min():.2f}%"])
        summary_data.append(['Most Liked Reel', f"{df['likes_count'].max():,} likes"])
        summary_data.append(['Most Viewed Reel', f"{df['views_count'].max():,} views"])
        
        return pd.DataFrame(summary_data, columns=['Metric', 'Value'])
    
    def _style_excel_file(self, filepath: str):
        """Apply styling to Excel file."""
        try:
            from openpyxl import load_workbook
            from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
            
            wb = load_workbook(filepath)
            
            # Style each sheet
            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                
                # Header styling
                header_font = Font(bold=True, color="FFFFFF")
                header_fill = PatternFill(start_color="FF6B6B", end_color="FF6B6B", fill_type="solid")
                
                for cell in ws[1]:
                    cell.font = header_font
                    cell.fill = header_fill
                    cell.alignment = Alignment(horizontal="center")
                
                # Auto-adjust column widths
                for column in ws.columns:
                    max_length = 0
                    column_letter = column[0].column_letter
                    
                    for cell in column:
                        try:
                            if len(str(cell.value)) > max_length:
                                max_length = len(str(cell.value))
                        except:
                            pass
                    
                    adjusted_width = min(max_length + 2, 50)
                    ws.column_dimensions[column_letter].width = adjusted_width
                
                # Add borders
                thin_border = Border(
                    left=Side(style='thin'),
                    right=Side(style='thin'),
                    top=Side(style='thin'),
                    bottom=Side(style='thin')
                )
                
                for row in ws.iter_rows():
                    for cell in row:
                        cell.border = thin_border
            
            wb.save(filepath)
            
        except ImportError:
            # If openpyxl styling fails, continue without styling
            pass
    
    def export_to_json(self, df: pd.DataFrame, stats: Dict[str, Any] = None,
                      filename: str = None) -> str:
        """
        Export data to JSON format.
        """
        if filename is None:
            filename = self.generate_filename("instagram_reels", "json")
        
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            export_data = {
                'data': df.to_dict('records'),
                'statistics': stats or {},
                'export_timestamp': datetime.now().isoformat(),
                'total_records': len(df),
                'columns': list(df.columns)
            }
            
            # Convert datetime objects to strings
            def convert_datetime(obj):
                if isinstance(obj, datetime):
                    return obj.isoformat()
                elif isinstance(obj, pd.Timestamp):
                    return obj.isoformat()
                return obj
            
            export_data = json.loads(json.dumps(export_data, default=convert_datetime))
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error exporting to JSON: {str(e)}")
    
    def create_download_link(self, filepath: str, label: str = None) -> str:
        """
        Create a download link for Streamlit.
        """
        if label is None:
            label = os.path.basename(filepath)
        
        with open(filepath, 'rb') as f:
            data = f.read()
        
        return st.download_button(
            label=f"📥 Download {label}",
            data=data,
            file_name=os.path.basename(filepath),
            mime=self._get_mime_type(filepath)
        )
    
    def _get_mime_type(self, filepath: str) -> str:
        """Get MIME type for file."""
        extension = os.path.splitext(filepath)[1].lower()
        
        mime_types = {
            '.csv': 'text/csv',
            '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            '.json': 'application/json',
            '.txt': 'text/plain'
        }
        
        return mime_types.get(extension, 'application/octet-stream')
    
    def cleanup_old_exports(self, max_age_days: int = 7):
        """
        Clean up old export files to manage disk space.
        """
        try:
            current_time = datetime.now()
            
            for filename in os.listdir(self.export_dir):
                filepath = os.path.join(self.export_dir, filename)
                
                if os.path.isfile(filepath):
                    file_age = current_time - datetime.fromtimestamp(os.path.getmtime(filepath))
                    
                    if file_age.days > max_age_days:
                        os.remove(filepath)
                        print(f"Removed old export file: {filename}")
                        
        except Exception as e:
            print(f"Error cleaning up export files: {e}")
    
    def export_summary_report(self, df: pd.DataFrame, stats: Dict[str, Any],
                            search_params: Dict[str, Any]) -> str:
        """
        Create a comprehensive summary report.
        """
        filename = self.generate_filename("reels_analysis_report", "txt")
        filepath = os.path.join(self.export_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("INSTAGRAM REELS ANALYSIS REPORT\n")
                f.write("=" * 50 + "\n\n")
                
                # Search parameters
                f.write("SEARCH PARAMETERS\n")
                f.write("-" * 20 + "\n")
                for key, value in search_params.items():
                    f.write(f"{key}: {value}\n")
                f.write("\n")
                
                # Summary statistics
                f.write("SUMMARY STATISTICS\n")
                f.write("-" * 20 + "\n")
                f.write(f"Total Reels Analyzed: {stats.get('total_reels', 0)}\n")
                f.write(f"Promotional Content: {stats.get('promotional_reels', 0)}\n")
                f.write(f"Average Engagement Rate: {stats.get('avg_engagement_rate', 0):.2f}%\n")
                f.write(f"Average Likes: {stats.get('avg_likes', 0):.0f}\n")
                f.write(f"Average Views: {stats.get('avg_views', 0):.0f}\n\n")
                
                # Top performers
                top_reels = df.nlargest(5, 'engagement_rate')
                f.write("TOP 5 PERFORMING REELS\n")
                f.write("-" * 20 + "\n")
                for idx, row in top_reels.iterrows():
                    f.write(f"Username: {row['username']}\n")
                    f.write(f"Engagement Rate: {row['engagement_rate']:.2f}%\n")
                    f.write(f"Likes: {row['likes_count']:,}\n")
                    f.write(f"Views: {row['views_count']:,}\n")
                    f.write(f"Caption: {row['caption'][:100]}...\n\n")
                
                # Top hashtags
                f.write("TOP HASHTAGS\n")
                f.write("-" * 20 + "\n")
                top_hashtags = stats.get('top_hashtags', [])[:10]
                for hashtag, count in top_hashtags:
                    f.write(f"{hashtag}: {count} uses\n")
                
                f.write(f"\nReport generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error creating summary report: {str(e)}")

# Global export manager instance
export_manager = ExportManager()

def export_dataframe(df: pd.DataFrame, format_type: str = 'csv', 
                    filename: str = None, **kwargs) -> str:
    """
    Convenience function to export DataFrame.
    """
    format_type = format_type.lower()
    
    if format_type == 'csv':
        return export_manager.export_to_csv(df, filename, **kwargs)
    elif format_type == 'excel':
        return export_manager.export_to_excel(df, filename=filename, **kwargs)
    elif format_type == 'json':
        return export_manager.export_to_json(df, filename=filename, **kwargs)
    else:
        raise ValueError(f"Unsupported format: {format_type}")

def create_download_button(filepath: str, label: str = None):
    """
    Create Streamlit download button.
    """
    return export_manager.create_download_link(filepath, label)