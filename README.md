# Instagram Reels Scraper

A sophisticated Python-based web application for discovering, analyzing, and exporting Instagram Reels content. Built with Streamlit, this tool provides comprehensive insights into trending content with advanced filtering and visualization capabilities.

## Features

### 🔍 **Smart Content Discovery**
- Search Instagram Reels by keywords (fashion, makeup, tech, etc.)
- Intelligent promotional content detection
- Advanced filtering by engagement metrics
- Real-time scraping progress tracking

### 📊 **Advanced Analytics**
- Engagement rate calculations and rankings
- Interactive data visualizations using Plotly
- Trend analysis over time
- Content type distribution (promotional vs organic)
- User performance analytics

### 🎨 **Modern Interface**
- Clean, responsive design with dark/light mode toggle
- Real-time progress indicators
- Interactive data tables with sorting and filtering
- Professional data visualizations

### 💾 **Export Capabilities**
- CSV export for data analysis
- Excel export with multiple sheets and styling
- JSON export for API integration
- Comprehensive analysis reports

## Installation

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/instagram-reels-scraper.git
   cd instagram-reels-scraper
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

## Usage

### Getting Started

1. **Launch the application**
   - Open your web browser to the local Streamlit URL
   - The interface will load with a clean, modern design

2. **Enter search criteria**
   - Input your target keyword (e.g., "fashion", "makeup", "tech")
   - Configure advanced options in the sidebar
   - Set engagement thresholds and content filters

3. **Start scraping**
   - Click the "Start Scraping" button
   - Monitor real-time progress
   - View results as they are processed

### Configuration Options

#### Basic Search
- **Keyword**: Main search term for Instagram Reels
- **Limit**: Number of reels to scrape (10-200)

#### Advanced Filters
- **Promotional Content Focus**: Filter for promotional content only
- **Minimum Engagement Rate**: Set engagement threshold (0-20%)
- **Minimum Likes**: Filter by like count
- **Minimum Views**: Filter by view count

#### Data Analysis
- **Sort Options**: Sort by engagement, likes, views, or date
- **Content Type Filter**: Show all, promotional only, or organic only
- **Search Within Results**: Find specific text in captions/usernames

### Export Options

#### Data Export
- **CSV Export**: Clean data for spreadsheet analysis
- **Excel Export**: Multi-sheet workbook with statistics
- **JSON Export**: Structured data for API integration

#### Reports
- **Analysis Report**: Comprehensive text summary
- **Statistics**: Engagement metrics and trends
- **User Analytics**: Creator performance data

## Architecture

### Core Components

#### `app.py` - Main Application
- Streamlit interface and user interactions
- Theme management (light/dark mode)
- Real-time progress tracking
- Data visualization integration

#### `scraper.py` - Data Collection Engine
- Instagram Reels scraping functionality
- Promotional content detection
- Rate limiting and ethical scraping practices
- Data validation and cleaning

#### `data_processor.py` - Analytics Engine
- DataFrame operations and transformations
- Engagement rate calculations
- Statistical analysis and filtering
- Trend analysis and user analytics

#### `visualizer.py` - Data Visualization
- Interactive charts using Plotly
- Theme-aware styling
- Multiple chart types (bar, line, pie, heatmap)
- Responsive design for all screen sizes

#### `export_manager.py` - Export Functionality
- Multi-format data export (CSV, Excel, JSON)
- Excel styling and formatting
- Report generation
- File management and cleanup

### Key Features Implementation

#### Promotional Content Detection
- Keyword-based classification with confidence scoring
- Multi-tier keyword system (high/medium/low confidence)
- Pattern recognition for discount codes and URLs
- Hashtag analysis for promotional indicators

#### Engagement Analytics
- Engagement rate calculation: (Likes / Views) × 100
- Performance tier classification (Low/Medium/High/Viral)
- Correlation analysis between metrics
- Trend analysis over time periods

#### Data Processing Pipeline
1. **Input Validation**: Keyword and parameter validation
2. **Ethical Scraping**: Rate-limited, public data only
3. **Data Cleaning**: Format standardization and validation
4. **Analysis**: Statistical calculations and trend analysis
5. **Visualization**: Interactive chart generation
6. **Export**: Multi-format data export with styling

## Ethical Considerations

### Data Collection
- **Public Data Only**: Scrapes only publicly available content
- **Rate Limiting**: Respects platform resources with delays
- **User Privacy**: No personal data storage or tracking
- **Educational Purpose**: Designed for research and analysis

### Best Practices
- Respect Instagram's Terms of Service
- Use for legitimate research and business intelligence
- Avoid excessive scraping that could impact platform performance
- Always cite data sources when publishing analysis

## Technical Specifications

### Dependencies
- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive data visualizations
- **Requests**: HTTP library for data collection
- **BeautifulSoup**: HTML parsing and extraction
- **OpenPyXL**: Excel file handling and styling

### Performance
- **Lazy Loading**: On-demand data and visualization loading
- **Caching**: Streamlit caching for expensive operations
- **Memory Management**: Efficient DataFrame operations
- **Responsive Design**: Optimized for desktop and mobile

### Browser Compatibility
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Troubleshooting

### Common Issues

#### "No results found"
- Try different keywords or broader search terms
- Reduce filter restrictions
- Check internet connection

#### "Export failed"
- Ensure sufficient disk space
- Check file permissions
- Try different export format

#### "Slow performance"
- Reduce the number of reels to scrape
- Close other browser tabs
- Check system resources

### Support

For technical issues or feature requests:
1. Check the troubleshooting section above
2. Review application logs in the terminal
3. Create an issue in the repository
4. Include error messages and system specifications

## Contributing

We welcome contributions! Please see our contributing guidelines:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Development Setup

```bash
# Install development dependencies
pip install -r requirements.txt
pip install pytest black flake8

# Run tests
pytest

# Code formatting
black .
flake8 .

# Start development server
streamlit run app.py
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This tool is for educational and research purposes only. Users are responsible for complying with Instagram's Terms of Service and applicable data protection regulations. The developers assume no responsibility for misuse of this software.

## Acknowledgments

- Streamlit team for the excellent framework
- Plotly for interactive visualization capabilities
- The open-source community for various dependencies
- Contributors and testers who helped improve the tool

---

**Instagram Reels Scraper** - Empowering data-driven insights with ethical data collection practices.