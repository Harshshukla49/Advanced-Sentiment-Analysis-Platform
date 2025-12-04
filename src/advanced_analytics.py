"""
Advanced Analytics Module
Topic modeling, clustering, and advanced insights
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.decomposition import LatentDirichletAllocation, NMF
from sklearn.cluster import KMeans
from collections import Counter
import re


class AdvancedAnalytics:
    """
    Advanced analytics for sentiment analysis
    """
    
    def __init__(self, n_topics: int = 5, n_clusters: int = 3):
        """
        Initialize advanced analytics
        
        Args:
            n_topics: Number of topics for topic modeling
            n_clusters: Number of clusters for clustering
        """
        self.n_topics = n_topics
        self.n_clusters = n_clusters
        self.lda_model = None
        self.nmf_model = None
        self.kmeans_model = None
        self.vectorizer = None
    
    def extract_topics_lda(self, texts: List[str], n_words: int = 10) -> List[List[str]]:
        """
        Extract topics using Latent Dirichlet Allocation
        
        Args:
            texts: List of texts
            n_words: Number of top words per topic
            
        Returns:
            List of topics with top words
        """
        # Vectorize
        self.vectorizer = CountVectorizer(max_features=1000, stop_words='english')
        doc_term_matrix = self.vectorizer.fit_transform(texts)
        
        # LDA
        self.lda_model = LatentDirichletAllocation(
            n_components=self.n_topics,
            random_state=42,
            max_iter=20
        )
        self.lda_model.fit(doc_term_matrix)
        
        # Extract topics
        feature_names = self.vectorizer.get_feature_names_out()
        topics = []
        
        for topic_idx, topic in enumerate(self.lda_model.components_):
            top_words_idx = topic.argsort()[-n_words:][::-1]
            top_words = [feature_names[i] for i in top_words_idx]
            topics.append(top_words)
        
        return topics
    
    def extract_topics_nmf(self, texts: List[str], n_words: int = 10) -> List[List[str]]:
        """
        Extract topics using Non-negative Matrix Factorization
        
        Args:
            texts: List of texts
            n_words: Number of top words per topic
            
        Returns:
            List of topics with top words
        """
        # Vectorize
        vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        doc_term_matrix = vectorizer.fit_transform(texts)
        
        # NMF
        self.nmf_model = NMF(n_components=self.n_topics, random_state=42)
        self.nmf_model.fit(doc_term_matrix)
        
        # Extract topics
        feature_names = vectorizer.get_feature_names_out()
        topics = []
        
        for topic_idx, topic in enumerate(self.nmf_model.components_):
            top_words_idx = topic.argsort()[-n_words:][::-1]
            top_words = [feature_names[i] for i in top_words_idx]
            topics.append(top_words)
        
        return topics
    
    def cluster_texts(self, texts: List[str]) -> np.ndarray:
        """
        Cluster texts using K-means
        
        Args:
            texts: List of texts
            
        Returns:
            Cluster labels
        """
        # Vectorize
        vectorizer = TfidfVectorizer(max_features=500, stop_words='english')
        vectors = vectorizer.fit_transform(texts)
        
        # K-means clustering
        self.kmeans_model = KMeans(n_clusters=self.n_clusters, random_state=42)
        labels = self.kmeans_model.fit_predict(vectors)
        
        return labels
    
    def extract_keywords(self, texts: List[str], top_n: int = 20) -> List[Tuple[str, int]]:
        """
        Extract most frequent keywords
        
        Args:
            texts: List of texts
            top_n: Number of top keywords
            
        Returns:
            List of (keyword, frequency) tuples
        """
        # Combine all texts
        all_text = ' '.join(texts).lower()
        
        # Extract words (filter out stopwords)
        words = re.findall(r'\b[a-z]{3,}\b', all_text)
        
        # Common stopwords
        stopwords = {
            'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'can',
            'had', 'her', 'was', 'one', 'our', 'out', 'day', 'get', 'has',
            'him', 'his', 'how', 'with', 'this', 'that', 'from', 'have',
            'they', 'will', 'what', 'been', 'more', 'when', 'your', 'there'
        }
        
        # Filter stopwords
        words = [w for w in words if w not in stopwords and len(w) > 3]
        
        # Count frequencies
        counter = Counter(words)
        
        return counter.most_common(top_n)
    
    def extract_hashtags(self, texts: List[str]) -> List[Tuple[str, int]]:
        """
        Extract and count hashtags
        
        Args:
            texts: List of texts
            
        Returns:
            List of (hashtag, count) tuples
        """
        all_text = ' '.join(texts)
        hashtags = re.findall(r'#\w+', all_text)
        counter = Counter([h.lower() for h in hashtags])
        
        return counter.most_common(20)
    
    def extract_mentions(self, texts: List[str]) -> List[Tuple[str, int]]:
        """
        Extract and count @mentions
        
        Args:
            texts: List of texts
            
        Returns:
            List of (mention, count) tuples
        """
        all_text = ' '.join(texts)
        mentions = re.findall(r'@\w+', all_text)
        counter = Counter([m.lower() for m in mentions])
        
        return counter.most_common(20)
    
    def analyze_engagement_sentiment(self, df: pd.DataFrame) -> Dict:
        """
        Analyze correlation between engagement and sentiment
        
        Args:
            df: DataFrame with sentiment and engagement metrics
            
        Returns:
            Dictionary with correlation statistics
        """
        stats = {}
        
        if 'sentiment' in df.columns:
            for sentiment in df['sentiment'].unique():
                sentiment_df = df[df['sentiment'] == sentiment]
                
                stats[sentiment] = {}
                
                if 'likes' in df.columns:
                    stats[sentiment]['avg_likes'] = sentiment_df['likes'].mean()
                
                if 'retweets' in df.columns:
                    stats[sentiment]['avg_retweets'] = sentiment_df['retweets'].mean()
                
                if 'replies' in df.columns:
                    stats[sentiment]['avg_replies'] = sentiment_df['replies'].mean()
                
                stats[sentiment]['count'] = len(sentiment_df)
        
        return stats
    
    def get_sentiment_drivers(self, df: pd.DataFrame, 
                             text_column: str = 'clean_text',
                             sentiment_column: str = 'sentiment',
                             top_n: int = 15) -> Dict[str, List[Tuple[str, float]]]:
        """
        Identify words that drive positive/negative sentiment
        
        Args:
            df: DataFrame with text and sentiment
            text_column: Column with text
            sentiment_column: Column with sentiment labels
            top_n: Number of top words per sentiment
            
        Returns:
            Dictionary with top words per sentiment
        """
        drivers = {}
        
        for sentiment in df[sentiment_column].unique():
            sentiment_texts = df[df[sentiment_column] == sentiment][text_column].tolist()
            keywords = self.extract_keywords(sentiment_texts, top_n=top_n)
            drivers[sentiment] = keywords
        
        return drivers
    
    def calculate_sentiment_score(self, sentiment: str) -> float:
        """
        Convert sentiment label to numerical score
        
        Args:
            sentiment: Sentiment label
            
        Returns:
            Numerical score (-1 to 1)
        """
        score_map = {
            'positive': 1.0,
            'neutral': 0.0,
            'negative': -1.0
        }
        return score_map.get(sentiment.lower(), 0.0)
    
    def get_overall_sentiment_score(self, df: pd.DataFrame, 
                                   sentiment_column: str = 'sentiment') -> float:
        """
        Calculate overall sentiment score for dataset
        
        Args:
            df: DataFrame with sentiment
            sentiment_column: Column with sentiment labels
            
        Returns:
            Overall sentiment score (-1 to 1)
        """
        scores = df[sentiment_column].apply(self.calculate_sentiment_score)
        return scores.mean()
