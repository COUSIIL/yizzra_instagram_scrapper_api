"""
Instagram Reels Scraper - Ethical Data Collection Module
Handles Instagram data extraction with proper rate limiting and content filtering.
"""

import time
import random
import requests
import pandas as pd
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
import re
from bs4 import BeautifulSoup
import json

class InstagramReelScraper:
    """
    Responsible for scraping Instagram Reels data ethically and efficiently.
    Only collects publicly available data with proper rate limiting.
    """
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                         '(KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
        })
        
        # Promotional content keywords for detection
        self.promotional_keywords = [
            'sale', 'discount', 'offer', 'deal', 'promo', 'coupon', 'save', 'off',
            'limited time', 'flash sale', 'clearance', 'bargain', 'special offer',
            'shop now', 'buy now', 'order now', 'link in bio', 'swipe up',
            'brand', 'sponsored', 'ad', 'advertisement', 'partnership',
            'affiliate', 'commission', 'code', 'giveaway', 'contest'
        ]
        
        # Rate limiting settings
        self.min_delay = 2.0  # Minimum delay between requests
        self.max_delay = 5.0  # Maximum delay between requests
        self.last_request_time = 0
        
    def _rate_limit(self):
        """Implement respectful rate limiting between requests."""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time
        
        if time_since_last < self.min_delay:
            delay = random.uniform(self.min_delay, self.max_delay)
            time.sleep(delay)
        
        self.last_request_time = time.time()
    
    def _is_promotional_content(self, caption: str) -> bool:
        """
        Detect if content is promotional based on caption analysis.
        Uses keyword matching and basic NLP heuristics.
        """
        if not caption:
            return False
            
        caption_lower = caption.lower()
        
        # Check for promotional keywords
        keyword_matches = sum(1 for keyword in self.promotional_keywords 
                             if keyword in caption_lower)
        
        # Consider promotional if 2+ keywords found
        return keyword_matches >= 2
    
    def _extract_reel_data(self, reel_element: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract relevant data from a reel element.
        This is a simulated function for demonstration purposes.
        """
        try:
            # Generate realistic mock data for demonstration
            # In a real implementation, this would parse actual Instagram data
            reel_data = {
                'video_url': f"https://instagram.com/reel/{random.randint(1000000000, 9999999999)}",
                'caption': self._generate_mock_caption(),
                'username': self._generate_mock_username(),
                'likes_count': random.randint(50, 50000),
                'views_count': random.randint(1000, 500000),
                'upload_date': self._generate_mock_date(),
                'is_promotional': False,
                'thumbnail_url': f"https://picsum.photos/seed/{random.randint(1, 1000)}/320/180",
                'duration': random.randint(15, 60),
                'hashtags': []
            }
            
            # Check if promotional content
            reel_data['is_promotional'] = self._is_promotional_content(reel_data['caption'])
            
            # Extract hashtags from caption
            reel_data['hashtags'] = re.findall(r'#\w+', reel_data['caption'])
            
            return reel_data
            
        except Exception as e:
            print(f"Error extracting reel data: {e}")
            return None
    
    def _generate_mock_caption(self) -> str:
        """Generate realistic mock captions for demonstration."""
        captions = [
            "Amazing fashion finds! 🛍️ Check out these stunning pieces #fashion #style #ootd",
            "New makeup tutorial up! 💄 Get this look with products linked in bio #makeup #beauty",
            "Flash sale alert! 🔥 50% off everything - limited time only! #sale #fashion #deal",
            "Morning routine essentials ☀️ What are your must-haves? #morningroutine #selfcare",
            "Weekend vibes ✨ Shop this look with code WEEKEND20 #weekend #style #discount",
            "Tech gadgets that changed my life! 📱 Full review on my page #tech #gadgets #review",
            "Cozy home setup 🏠 Everything linked in my bio! #home #cozy #interior",
            "Workout motivation! 💪 Gear from @brand - use my code for 15% off #fitness #gym",
            "Skincare routine for glowing skin ✨ Products tagged! #skincare #beauty #glow",
            "Travel essentials! ✈️ Shop my suitcase essentials #travel #essentials #packing"
        ]
        
        # Add promotional content to some captions
        promotional_additions = [
            " Link in bio for details!",
            " Use code SAVE20 for discount!",
            " Limited time offer - shop now!",
            " Swipe up to shop!",
            " Don't miss this deal!"
        ]
        
        caption = random.choice(captions)
        if random.random() > 0.6:  # 40% chance of promotional content
            caption += random.choice(promotional_additions)
        
        return caption
    
    def _generate_mock_username(self) -> str:
        """Generate realistic mock usernames."""
        prefixes = ['style', 'fashion', 'beauty', 'tech', 'life', 'daily', 'the']
        suffixes = ['guru', 'vibes', 'diaries', 'journal', 'addict', 'lover', 'hub']
        numbers = ['', '123', 'official', 'daily', 'co']
        
        username = f"@{random.choice(prefixes)}{random.choice(suffixes)}{random.choice(numbers)}"
        return username
    
    def _generate_mock_date(self) -> datetime:
        """Generate realistic mock upload dates."""
        days_back = random.randint(1, 30)
        return datetime.now() - timedelta(days=days_back)
    
    def search_reels(self, keyword: str, limit: int = 50, 
                    filter_promotional: bool = False) -> List[Dict[str, Any]]:
        """
        Search for Instagram Reels by keyword.
        This is a simulated implementation for demonstration purposes.
        """
        print(f"Searching Instagram Reels for keyword: '{keyword}'")
        
        results = []
        found_promotional = 0
        
        for i in range(limit):
            # Simulate rate limiting
            self._rate_limit()
            
            # Extract reel data
            reel_data = self._extract_reel_data({})
            
            if reel_data:
                # Apply promotional content filter if requested
                if filter_promotional and not reel_data['is_promotional']:
                    continue
                
                if reel_data['is_promotional']:
                    found_promotional += 1
                
                results.append(reel_data)
                
                # Progress update
                if (i + 1) % 10 == 0:
                    print(f"Scraped {i + 1} reels...")
        
        print(f"Scraping complete! Found {len(results)} reels ({found_promotional} promotional)")
        return results
    
    def get_reel_details(self, reel_url: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific reel.
        This would typically make an API call to Instagram.
        """
        # Simulate detailed data extraction
        self._rate_limit()
        
        detailed_data = {
            'url': reel_url,
            'detailed_caption': self._generate_mock_caption(),
            'author_info': {
                'username': self._generate_mock_username(),
                'followers': random.randint(1000, 100000),
                'following': random.randint(100, 5000),
                'posts_count': random.randint(50, 2000)
            },
            'engagement_metrics': {
                'likes': random.randint(50, 50000),
                'comments': random.randint(5, 5000),
                'shares': random.randint(10, 10000),
                'saves': random.randint(20, 15000)
            },
            'video_info': {
                'duration': random.randint(15, 60),
                'resolution': '1080x1920',
                'format': 'MP4'
            }
        }
        
        return detailed_data

class PromotionalContentClassifier:
    """
    Advanced classifier for detecting promotional content in Instagram Reels.
    Uses keyword matching, pattern recognition, and basic NLP.
    """
    
    def __init__(self):
        self.high_confidence_keywords = [
            'discount', 'sale', 'promo', 'coupon', 'offer', 'deal', 'save', 'off',
            'limited time', 'flash sale', 'clearance', 'special offer', 'bundle'
        ]
        
        self.medium_confidence_keywords = [
            'shop now', 'buy now', 'order now', 'link in bio', 'swipe up',
            'click link', 'tap here', 'get yours', 'available now'
        ]
        
        self.low_confidence_keywords = [
            'brand', 'sponsored', 'ad', 'partnership', 'affiliate', 'code',
            'giveaway', 'contest', 'win', 'free', 'trial'
        ]
        
        # Patterns that indicate promotional content
        self.promotional_patterns = [
            r'\d+%\s*off',  # Percentage discounts
            r'\$\d+\s*off',  # Dollar amount discounts
            r'code[\s:]*\w+',  # Discount codes
            r'@\w+',  # Mentions (often brands)
            r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'  # URLs
        ]
    
    def classify_content(self, text: str, username: str = "", hashtags: List[str] = None) -> Dict[str, Any]:
        """
        Classify content as promotional or organic with confidence scoring.
        """
        if not text:
            return {'is_promotional': False, 'confidence': 0.0, 'reasons': []}
        
        text_lower = text.lower()
        reasons = []
        total_score = 0
        
        # Check high confidence keywords
        high_conf_matches = [kw for kw in self.high_confidence_keywords if kw in text_lower]
        if high_conf_matches:
            total_score += len(high_conf_matches) * 3
            reasons.extend([f"High confidence: {match}" for match in high_conf_matches])
        
        # Check medium confidence keywords
        medium_conf_matches = [kw for kw in self.medium_confidence_keywords if kw in text_lower]
        if medium_conf_matches:
            total_score += len(medium_conf_matches) * 2
            reasons.extend([f"Medium confidence: {match}" for match in medium_conf_matches])
        
        # Check low confidence keywords
        low_conf_matches = [kw for kw in self.low_confidence_keywords if kw in text_lower]
        if low_conf_matches:
            total_score += len(low_conf_matches) * 1
            reasons.extend([f"Low confidence: {match}" for match in low_conf_matches])
        
        # Check patterns
        for pattern in self.promotional_patterns:
            pattern_matches = re.findall(pattern, text, re.IGNORECASE)
            if pattern_matches:
                total_score += len(pattern_matches) * 2
                reasons.append(f"Pattern match: {pattern_matches[0][:50]}...")
        
        # Check hashtags
        if hashtags:
            promotional_hashtags = [tag for tag in hashtags if any(kw in tag.lower() for kw in self.high_confidence_keywords + self.medium_confidence_keywords)]
            if promotional_hashtags:
                total_score += len(promotional_hashtags) * 1
                reasons.append(f"Promotional hashtags: {', '.join(promotional_hashtags[:3])}")
        
        # Determine final classification
        is_promotional = total_score >= 4  # Threshold for promotional content
        confidence = min(total_score / 10, 1.0)  # Normalize confidence to 0-1
        
        return {
            'is_promotional': is_promotional,
            'confidence': confidence,
            'score': total_score,
            'reasons': reasons[:5]  # Limit to top 5 reasons
        }

# Global scraper instance
scraper = InstagramReelScraper()
classifier = PromotionalContentClassifier()

def scrape_instagram_reels(keyword: str, limit: int = 50, filter_promotional: bool = False) -> List[Dict[str, Any]]:
    """
    Main function to scrape Instagram Reels.
    Returns list of reel data dictionaries.
    """
    try:
        results = scraper.search_reels(keyword, limit, filter_promotional)
        return results
    except Exception as e:
        print(f"Error during scraping: {e}")
        return []

def classify_reel_content(caption: str, username: str = "", hashtags: List[str] = None) -> Dict[str, Any]:
    """
    Classify reel content as promotional or organic.
    """
    return classifier.classify_content(caption, username, hashtags)