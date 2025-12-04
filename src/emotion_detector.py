"""
Emotion Detection Module
Detects emotions (joy, sadness, anger, fear, surprise) from text
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Tuple
import re
from collections import Counter


class EmotionDetector:
    """
    Detect emotions in text using lexicon-based and ML approaches
    """
    
    def __init__(self):
        """Initialize emotion detector with emotion lexicons"""
        
        # Emotion lexicons (basic version - can be expanded)
        self.emotion_lexicons = {
            'joy': [
                'happy', 'joy', 'excited', 'wonderful', 'amazing', 'fantastic', 
                'great', 'excellent', 'love', 'beautiful', 'perfect', 'awesome',
                'delighted', 'pleased', 'cheerful', 'ecstatic', 'thrilled',
                'blessed', 'grateful', 'lucky', '😊', '😃', '😄', '❤️', '🎉'
            ],
            'sadness': [
                'sad', 'unhappy', 'disappointed', 'depressed', 'miserable',
                'upset', 'crying', 'tears', 'heartbroken', 'lonely', 'sorry',
                'unfortunately', 'regret', 'miss', 'lost', 'hurt', 'pain',
                '😢', '😭', '😔', '💔', '☹️'
            ],
            'anger': [
                'angry', 'mad', 'furious', 'annoyed', 'irritated', 'frustrated',
                'hate', 'disgusted', 'outraged', 'rage', 'awful', 'terrible',
                'worst', 'horrible', 'stupid', 'ridiculous', 'pathetic',
                '😠', '😡', '🤬', '💢'
            ],
            'fear': [
                'afraid', 'scared', 'worried', 'anxious', 'nervous', 'terrified',
                'panic', 'frightened', 'concerned', 'stress', 'danger', 'risk',
                'threat', 'uncertain', 'doubt', 'fear', '😨', '😰', '😱'
            ],
            'surprise': [
                'surprised', 'shocked', 'amazed', 'astonished', 'unexpected',
                'wow', 'omg', 'unbelievable', 'incredible', 'stunning',
                'speechless', 'mind-blowing', '😮', '😲', '🤯', '‼️'
            ]
        }
        
        # Compile patterns for efficient matching
        self.emotion_patterns = {}
        for emotion, words in self.emotion_lexicons.items():
            pattern = '|'.join([re.escape(word) for word in words])
            self.emotion_patterns[emotion] = re.compile(pattern, re.IGNORECASE)
    
    def detect_emotions(self, text: str) -> Dict[str, float]:
        """
        Detect emotions in text
        
        Args:
            text: Input text
            
        Returns:
            Dictionary with emotion scores
        """
        text_lower = text.lower()
        emotions = {}
        total_matches = 0
        
        # Count matches for each emotion
        for emotion, pattern in self.emotion_patterns.items():
            matches = len(pattern.findall(text))
            emotions[emotion] = matches
            total_matches += matches
        
        # Normalize scores
        if total_matches > 0:
            emotions = {k: v/total_matches for k, v in emotions.items()}
        else:
            emotions = {k: 0.0 for k in emotions.keys()}
        
        return emotions
    
    def get_dominant_emotion(self, text: str) -> Tuple[str, float]:
        """
        Get the dominant emotion in text
        
        Args:
            text: Input text
            
        Returns:
            Tuple of (emotion, score)
        """
        emotions = self.detect_emotions(text)
        if max(emotions.values()) == 0:
            return ('neutral', 0.0)
        
        dominant = max(emotions.items(), key=lambda x: x[1])
        return dominant
    
    def analyze_dataframe(self, df: pd.DataFrame, text_column: str = 'text') -> pd.DataFrame:
        """
        Analyze emotions in a dataframe
        
        Args:
            df: Input dataframe
            text_column: Column containing text
            
        Returns:
            DataFrame with emotion columns added
        """
        df_copy = df.copy()
        
        # Detect emotions for each text
        emotion_results = df_copy[text_column].apply(self.detect_emotions)
        
        # Create columns for each emotion
        for emotion in self.emotion_lexicons.keys():
            df_copy[f'emotion_{emotion}'] = emotion_results.apply(lambda x: x[emotion])
        
        # Add dominant emotion
        dominant_emotions = df_copy[text_column].apply(self.get_dominant_emotion)
        df_copy['dominant_emotion'] = dominant_emotions.apply(lambda x: x[0])
        df_copy['emotion_confidence'] = dominant_emotions.apply(lambda x: x[1])
        
        return df_copy
    
    def get_emotion_distribution(self, df: pd.DataFrame) -> pd.Series:
        """
        Get distribution of dominant emotions
        
        Args:
            df: DataFrame with dominant_emotion column
            
        Returns:
            Series with emotion counts
        """
        if 'dominant_emotion' not in df.columns:
            raise ValueError("DataFrame must have 'dominant_emotion' column")
        
        return df['dominant_emotion'].value_counts()
    
    def get_emotion_stats(self, df: pd.DataFrame) -> Dict:
        """
        Get emotion statistics
        
        Args:
            df: DataFrame with emotion columns
            
        Returns:
            Dictionary with emotion statistics
        """
        stats = {}
        
        for emotion in self.emotion_lexicons.keys():
            col_name = f'emotion_{emotion}'
            if col_name in df.columns:
                stats[emotion] = {
                    'mean': df[col_name].mean(),
                    'max': df[col_name].max(),
                    'count': (df[col_name] > 0).sum()
                }
        
        return stats
