"""
Database Integration Module
Store and retrieve sentiment analysis results
"""

import sqlite3
import pandas as pd
from datetime import datetime
from typing import List, Dict, Optional
import os
import json


class SentimentDatabase:
    """
    SQLite database for storing sentiment analysis results
    """
    
    def __init__(self, db_path: str = 'data/sentiment_analysis.db'):
        """
        Initialize database connection
        
        Args:
            db_path: Path to SQLite database file
        """
        # Ensure directory exists
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self.db_path = db_path
        self.conn = None
        self.create_tables()
    
    def connect(self):
        """Create database connection"""
        self.conn = sqlite3.connect(self.db_path)
        return self.conn
    
    def close(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
    
    def create_tables(self):
        """Create necessary tables"""
        conn = self.connect()
        cursor = conn.cursor()
        
        # Analysis runs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_runs (
                run_id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_name TEXT,
                run_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total_tweets INTEGER,
                model_name TEXT,
                model_score REAL,
                notes TEXT
            )
        ''')
        
        # Tweets table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tweets (
                tweet_id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id INTEGER,
                original_text TEXT,
                clean_text TEXT,
                sentiment TEXT,
                confidence REAL,
                dominant_emotion TEXT,
                emotion_confidence REAL,
                likes INTEGER DEFAULT 0,
                retweets INTEGER DEFAULT 0,
                replies INTEGER DEFAULT 0,
                date TIMESTAMP,
                username TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (run_id) REFERENCES analysis_runs(run_id)
            )
        ''')
        
        # Emotions table (detailed emotion scores)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emotions (
                emotion_id INTEGER PRIMARY KEY AUTOINCREMENT,
                tweet_id INTEGER,
                joy REAL DEFAULT 0,
                sadness REAL DEFAULT 0,
                anger REAL DEFAULT 0,
                fear REAL DEFAULT 0,
                surprise REAL DEFAULT 0,
                neutral REAL DEFAULT 0,
                FOREIGN KEY (tweet_id) REFERENCES tweets(tweet_id)
            )
        ''')
        
        # Keywords table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS keywords (
                keyword_id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id INTEGER,
                keyword TEXT,
                frequency INTEGER,
                sentiment TEXT,
                FOREIGN KEY (run_id) REFERENCES analysis_runs(run_id)
            )
        ''')
        
        # Hashtags table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS hashtags (
                hashtag_id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id INTEGER,
                hashtag TEXT,
                count INTEGER,
                FOREIGN KEY (run_id) REFERENCES analysis_runs(run_id)
            )
        ''')
        
        conn.commit()
        self.close()
    
    def create_analysis_run(self, run_name: str, total_tweets: int,
                          model_name: str = None, model_score: float = None,
                          notes: str = None) -> int:
        """
        Create a new analysis run
        
        Args:
            run_name: Name of the analysis run
            total_tweets: Total number of tweets
            model_name: ML model name
            model_score: Model performance score
            notes: Additional notes
            
        Returns:
            run_id: ID of created run
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO analysis_runs (run_name, total_tweets, model_name, model_score, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (run_name, total_tweets, model_name, model_score, notes))
        
        run_id = cursor.lastrowid
        conn.commit()
        self.close()
        
        return run_id
    
    def insert_tweet(self, run_id: int, tweet_data: Dict) -> int:
        """
        Insert a tweet record
        
        Args:
            run_id: Analysis run ID
            tweet_data: Dictionary with tweet information
            
        Returns:
            tweet_id: ID of inserted tweet
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        # Convert date to string if it's a datetime object
        date_value = tweet_data.get('date', None)
        if date_value and hasattr(date_value, 'isoformat'):
            date_value = date_value.isoformat()
        
        cursor.execute('''
            INSERT INTO tweets (
                run_id, original_text, clean_text, sentiment, confidence,
                dominant_emotion, emotion_confidence, likes, retweets, replies,
                date, username
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            run_id,
            tweet_data.get('original_text', ''),
            tweet_data.get('clean_text', ''),
            tweet_data.get('sentiment', ''),
            tweet_data.get('confidence', 0.0),
            tweet_data.get('dominant_emotion', ''),
            tweet_data.get('emotion_confidence', 0.0),
            tweet_data.get('likes', 0),
            tweet_data.get('retweets', 0),
            tweet_data.get('replies', 0),
            date_value,
            tweet_data.get('username', '')
        ))
        
        tweet_id = cursor.lastrowid
        conn.commit()
        self.close()
        
        return tweet_id
    
    def insert_emotions(self, tweet_id: int, emotions: Dict):
        """
        Insert emotion scores for a tweet
        
        Args:
            tweet_id: Tweet ID
            emotions: Dictionary with emotion scores
        """
        conn = self.connect()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO emotions (tweet_id, joy, sadness, anger, fear, surprise, neutral)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            tweet_id,
            emotions.get('joy', 0.0),
            emotions.get('sadness', 0.0),
            emotions.get('anger', 0.0),
            emotions.get('fear', 0.0),
            emotions.get('surprise', 0.0),
            emotions.get('neutral', 0.0)
        ))
        
        conn.commit()
        self.close()
    
    def insert_dataframe(self, run_id: int, df: pd.DataFrame) -> int:
        """
        Insert entire DataFrame of tweets
        
        Args:
            run_id: Analysis run ID
            df: DataFrame with tweet data
            
        Returns:
            Number of tweets inserted
        """
        count = 0
        
        for _, row in df.iterrows():
            tweet_data = {
                'original_text': row.get('text', ''),
                'clean_text': row.get('clean_text', ''),
                'sentiment': row.get('sentiment', ''),
                'confidence': row.get('confidence', 0.0),
                'dominant_emotion': row.get('dominant_emotion', ''),
                'emotion_confidence': row.get('emotion_confidence', 0.0),
                'likes': row.get('likes', 0),
                'retweets': row.get('retweets', 0),
                'replies': row.get('replies', 0),
                'date': row.get('date', None),
                'username': row.get('username', '')
            }
            
            tweet_id = self.insert_tweet(run_id, tweet_data)
            
            # Insert emotions if available
            if 'emotion_joy' in row:
                emotions = {
                    'joy': row.get('emotion_joy', 0.0),
                    'sadness': row.get('emotion_sadness', 0.0),
                    'anger': row.get('emotion_anger', 0.0),
                    'fear': row.get('emotion_fear', 0.0),
                    'surprise': row.get('emotion_surprise', 0.0),
                    'neutral': row.get('emotion_neutral', 0.0)
                }
                self.insert_emotions(tweet_id, emotions)
            
            count += 1
        
        return count
    
    def get_analysis_runs(self) -> pd.DataFrame:
        """Get all analysis runs"""
        conn = self.connect()
        df = pd.read_sql_query('SELECT * FROM analysis_runs ORDER BY run_date DESC', conn)
        self.close()
        return df
    
    def get_tweets_by_run(self, run_id: int) -> pd.DataFrame:
        """Get all tweets for a specific run"""
        conn = self.connect()
        df = pd.read_sql_query(f'SELECT * FROM tweets WHERE run_id = {run_id}', conn)
        self.close()
        return df
    
    def get_sentiment_distribution(self, run_id: int = None) -> pd.DataFrame:
        """Get sentiment distribution"""
        conn = self.connect()
        
        if run_id:
            query = f'''
                SELECT sentiment, COUNT(*) as count
                FROM tweets
                WHERE run_id = {run_id}
                GROUP BY sentiment
            '''
        else:
            query = '''
                SELECT sentiment, COUNT(*) as count
                FROM tweets
                GROUP BY sentiment
            '''
        
        df = pd.read_sql_query(query, conn)
        self.close()
        return df
    
    def get_emotion_distribution(self, run_id: int = None) -> pd.DataFrame:
        """Get emotion distribution"""
        conn = self.connect()
        
        if run_id:
            query = f'''
                SELECT dominant_emotion, COUNT(*) as count
                FROM tweets
                WHERE run_id = {run_id}
                GROUP BY dominant_emotion
            '''
        else:
            query = '''
                SELECT dominant_emotion, COUNT(*) as count
                FROM tweets
                GROUP BY dominant_emotion
            '''
        
        df = pd.read_sql_query(query, conn)
        self.close()
        return df
    
    def get_statistics(self, run_id: int = None) -> Dict:
        """Get comprehensive statistics"""
        conn = self.connect()
        cursor = conn.cursor()
        
        where_clause = f'WHERE run_id = {run_id}' if run_id else ''
        
        # Total tweets
        cursor.execute(f'SELECT COUNT(*) FROM tweets {where_clause}')
        total_tweets = cursor.fetchone()[0]
        
        # Sentiment counts
        cursor.execute(f'''
            SELECT sentiment, COUNT(*) FROM tweets {where_clause} GROUP BY sentiment
        ''')
        sentiment_counts = {row[0]: row[1] for row in cursor.fetchall()}
        
        # Average confidence
        cursor.execute(f'SELECT AVG(confidence) FROM tweets {where_clause}')
        avg_confidence = cursor.fetchone()[0] or 0
        
        # Engagement stats
        cursor.execute(f'''
            SELECT SUM(likes), SUM(retweets), SUM(replies)
            FROM tweets {where_clause}
        ''')
        engagement = cursor.fetchone()
        
        self.close()
        
        return {
            'total_tweets': total_tweets,
            'sentiment_distribution': sentiment_counts,
            'avg_confidence': avg_confidence,
            'total_likes': engagement[0] or 0,
            'total_retweets': engagement[1] or 0,
            'total_replies': engagement[2] or 0
        }
    
    def search_tweets(self, search_text: str, run_id: int = None) -> pd.DataFrame:
        """Search tweets by text"""
        conn = self.connect()
        
        where_clause = f"WHERE original_text LIKE '%{search_text}%'"
        if run_id:
            where_clause += f' AND run_id = {run_id}'
        
        df = pd.read_sql_query(f'SELECT * FROM tweets {where_clause}', conn)
        self.close()
        return df
    
    def delete_run(self, run_id: int):
        """Delete an analysis run and all associated data"""
        conn = self.connect()
        cursor = conn.cursor()
        
        # Delete emotions
        cursor.execute('DELETE FROM emotions WHERE tweet_id IN (SELECT tweet_id FROM tweets WHERE run_id = ?)', (run_id,))
        
        # Delete tweets
        cursor.execute('DELETE FROM tweets WHERE run_id = ?', (run_id,))
        
        # Delete keywords and hashtags
        cursor.execute('DELETE FROM keywords WHERE run_id = ?', (run_id,))
        cursor.execute('DELETE FROM hashtags WHERE run_id = ?', (run_id,))
        
        # Delete run
        cursor.execute('DELETE FROM analysis_runs WHERE run_id = ?', (run_id,))
        
        conn.commit()
        self.close()
    
    def export_to_csv(self, run_id: int, output_path: str):
        """Export run data to CSV"""
        df = self.get_tweets_by_run(run_id)
        df.to_csv(output_path, index=False)
        return output_path
