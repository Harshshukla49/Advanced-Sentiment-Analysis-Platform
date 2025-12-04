"""
Data Collection Module - Twitter Sentiment Analysis
This module handles scraping tweets using SNScrape (no API keys required)
"""

import pandas as pd
from datetime import datetime, timedelta
import os
from typing import List, Dict, Optional
import logging

# Try to import snscrape, fallback to mock data if not available
try:
    import snscrape.modules.twitter as sntwitter
    SNSCRAPE_AVAILABLE = True
except (ImportError, AttributeError) as e:
    logging.warning(f"SNScrape not available or incompatible: {e}. Using mock data for demonstration.")
    SNSCRAPE_AVAILABLE = False

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class TwitterDataCollector:
    """
    A class to collect tweets from Twitter using SNScrape
    """
    
    def __init__(self, output_dir: str = "data/raw"):
        """
        Initialize the data collector
        
        Args:
            output_dir: Directory to save scraped data
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def _generate_mock_tweets(self, keyword: str, max_tweets: int) -> List[Dict]:
        """
        Generate mock tweet data for demonstration when SNScrape is not available
        """
        import random
        import uuid

        # Sample tweet templates
        positive_templates = [
            f"I love {keyword}! Amazing experience! 🚀",
            f"Best {keyword} ever! Highly recommend! 👍",
            f"Fantastic {keyword}! Exceeded expectations! ⭐",
            f"Super happy with {keyword}! Great quality! 💯",
            f"{keyword} is incredible! Worth every penny! 🔥"
        ]

        negative_templates = [
            f"Disappointed with {keyword}. Poor quality 😞",
            f"{keyword} is terrible. Complete waste of money 💸",
            f"Awful experience with {keyword}. Never again 🙅",
            f"{keyword} failed miserably. Very frustrating 😤",
            f"Worst {keyword} ever. Total disaster 🚨"
        ]

        neutral_templates = [
            f"{keyword} is okay. Nothing special 🤷",
            f"Average experience with {keyword} 📊",
            f"{keyword} gets the job done. Standard stuff 📝",
            f"Decent {keyword}. What you'd expect 🤔",
            f"{keyword} is fine. No complaints really 😐"
        ]

        all_templates = positive_templates + negative_templates + neutral_templates
        tweets_list = []

        for i in range(max_tweets):
            template = random.choice(all_templates)
            tweets_list.append({
                'date': datetime.now() - timedelta(days=random.randint(0, 30)),
                'tweet_id': str(uuid.uuid4().int)[:18],
                'text': template,
                'username': f"user{random.randint(1000, 9999)}",
                'likes': random.randint(0, 1000),
                'retweets': random.randint(0, 500),
                'replies': random.randint(0, 100),
                'language': 'en',
                'source': 'Twitter Web App'
            })

        return tweets_list

    def scrape_tweets(
        self,
        keyword: str,
        max_tweets: int = 1000,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
        lang: str = "en"
    ) -> pd.DataFrame:
        """
        Scrape tweets based on keyword/hashtag

        Args:
            keyword: Search term (e.g., '#Jio5G', '#Cricket', 'Flipkart')
            max_tweets: Maximum number of tweets to scrape
            start_date: Start date in 'YYYY-MM-DD' format
            end_date: End date in 'YYYY-MM-DD' format
            lang: Language code (default: 'en' for English)

        Returns:
            DataFrame containing scraped tweets
        """
        logger.info(f"Starting to scrape tweets for keyword: {keyword}")

        if not SNSCRAPE_AVAILABLE:
            logger.warning("Using mock data for demonstration")
            tweets_list = self._generate_mock_tweets(keyword, max_tweets)
        else:
            # Build search query
            query = f"{keyword} lang:{lang}"

            if start_date and end_date:
                query += f" since:{start_date} until:{end_date}"
            elif start_date:
                query += f" since:{start_date}"
            elif end_date:
                query += f" until:{end_date}"

            # Lists to store tweet data
            tweets_list = []

            try:
                # Scrape tweets
                for i, tweet in enumerate(sntwitter.TwitterSearchScraper(query).get_items()):
                    if i >= max_tweets:
                        break

                    tweets_list.append({
                        'date': tweet.date,
                        'tweet_id': tweet.id,
                        'text': tweet.rawContent,
                        'username': tweet.user.username,
                        'likes': tweet.likeCount,
                        'retweets': tweet.retweetCount,
                        'replies': tweet.replyCount,
                        'language': tweet.lang,
                        'source': tweet.sourceLabel if hasattr(tweet, 'sourceLabel') else None
                    })

                    # Log progress
                    if (i + 1) % 100 == 0:
                        logger.info(f"Scraped {i + 1} tweets...")

                logger.info(f"Successfully scraped {len(tweets_list)} tweets")

            except Exception as e:
                logger.error(f"Error scraping tweets: {str(e)}")
                if len(tweets_list) > 0:
                    logger.info(f"Returning {len(tweets_list)} tweets collected before error")
                else:
                    raise

        # Convert to DataFrame
        df = pd.DataFrame(tweets_list)

        return df
    
    def scrape_multiple_keywords(
        self,
        keywords: List[str],
        tweets_per_keyword: int = 500,
        **kwargs
    ) -> pd.DataFrame:
        """
        Scrape tweets for multiple keywords
        
        Args:
            keywords: List of search terms
            tweets_per_keyword: Number of tweets per keyword
            **kwargs: Additional arguments passed to scrape_tweets
        
        Returns:
            Combined DataFrame with all tweets
        """
        all_tweets = []
        
        for keyword in keywords:
            logger.info(f"Processing keyword: {keyword}")
            try:
                df = self.scrape_tweets(
                    keyword=keyword,
                    max_tweets=tweets_per_keyword,
                    **kwargs
                )
                df['keyword'] = keyword
                all_tweets.append(df)
            except Exception as e:
                logger.error(f"Failed to scrape {keyword}: {str(e)}")
                continue
        
        if not all_tweets:
            raise ValueError("No tweets were successfully scraped")
        
        # Combine all dataframes
        combined_df = pd.concat(all_tweets, ignore_index=True)
        
        # Remove duplicates (same tweet might appear in multiple keyword searches)
        combined_df = combined_df.drop_duplicates(subset=['tweet_id'], keep='first')
        
        logger.info(f"Total unique tweets collected: {len(combined_df)}")
        
        return combined_df
    
    def save_tweets(self, df: pd.DataFrame, filename: str = "scraped_tweets.csv") -> str:
        """
        Save scraped tweets to CSV file
        
        Args:
            df: DataFrame containing tweets
            filename: Output filename
        
        Returns:
            Full path to saved file
        """
        filepath = os.path.join(self.output_dir, filename)
        df.to_csv(filepath, index=False, encoding='utf-8')
        logger.info(f"Tweets saved to: {filepath}")
        return filepath
    
    def get_trending_tweets(
        self,
        keyword: str,
        days_back: int = 7,
        max_tweets: int = 1000
    ) -> pd.DataFrame:
        """
        Get tweets from the last N days
        
        Args:
            keyword: Search term
            days_back: Number of days to look back
            max_tweets: Maximum tweets to collect
        
        Returns:
            DataFrame with recent tweets
        """
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days_back)
        
        df = self.scrape_tweets(
            keyword=keyword,
            max_tweets=max_tweets,
            start_date=start_date.strftime('%Y-%m-%d'),
            end_date=end_date.strftime('%Y-%m-%d')
        )
        
        return df
    
    def get_dataset_info(self, df: pd.DataFrame) -> Dict:
        """
        Get information about the scraped dataset
        
        Args:
            df: DataFrame containing tweets
        
        Returns:
            Dictionary with dataset statistics
        """
        info = {
            'total_tweets': len(df),
            'date_range': {
                'start': df['date'].min(),
                'end': df['date'].max()
            },
            'unique_users': df['username'].nunique(),
            'total_likes': df['likes'].sum(),
            'total_retweets': df['retweets'].sum(),
            'avg_likes': df['likes'].mean(),
            'avg_retweets': df['retweets'].mean(),
            'languages': df['language'].value_counts().to_dict() if 'language' in df.columns else None
        }
        
        if 'keyword' in df.columns:
            info['tweets_per_keyword'] = df['keyword'].value_counts().to_dict()
        
        return info


# Example usage
if __name__ == "__main__":
    # Initialize collector
    collector = TwitterDataCollector()
    
    # Example 1: Scrape tweets for a single keyword
    print("=== Example 1: Single Keyword ===")
    df_single = collector.scrape_tweets(
        keyword="#Jio5G",
        max_tweets=500
    )
    print(f"Collected {len(df_single)} tweets")
    print(df_single.head())
    
    # Save to CSV
    collector.save_tweets(df_single, "jio5g_tweets.csv")
    
    # Example 2: Scrape tweets for multiple keywords
    print("\n=== Example 2: Multiple Keywords ===")
    keywords = ["#Jio5G", "#Cricket", "#Flipkart"]
    df_multiple = collector.scrape_multiple_keywords(
        keywords=keywords,
        tweets_per_keyword=300
    )
    print(f"Collected {len(df_multiple)} unique tweets")
    
    # Example 3: Get trending tweets from last 7 days
    print("\n=== Example 3: Recent Tweets ===")
    df_recent = collector.get_trending_tweets(
        keyword="india",
        days_back=7,
        max_tweets=200
    )
    print(f"Collected {len(df_recent)} recent tweets")
    
    # Get dataset info
    print("\n=== Dataset Information ===")
    info = collector.get_dataset_info(df_recent)
    for key, value in info.items():
        print(f"{key}: {value}")
