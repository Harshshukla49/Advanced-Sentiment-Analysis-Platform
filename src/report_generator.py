"""
Report Generator Module
Generate PDF and Excel reports
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os
from typing import Dict, List
import numpy as np


class ReportGenerator:
    """
    Generate professional reports for sentiment analysis
    """
    
    def __init__(self, output_dir: str = 'reports'):
        """Initialize report generator"""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
    
    def generate_excel_report(self, df: pd.DataFrame, 
                             stats: Dict,
                             filename: str = None) -> str:
        """
        Generate comprehensive Excel report
        
        Args:
            df: DataFrame with analysis results
            stats: Dictionary with statistics
            filename: Output filename
            
        Returns:
            Path to generated file
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'sentiment_report_{timestamp}.xlsx'
        
        filepath = os.path.join(self.output_dir, filename)
        
        # Create Excel writer
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            # Sheet 1: Full Data
            df.to_excel(writer, sheet_name='Full Data', index=False)
            
            # Sheet 2: Summary Statistics
            if 'sentiment' in df.columns:
                summary_df = pd.DataFrame({
                    'Sentiment': df['sentiment'].value_counts().index,
                    'Count': df['sentiment'].value_counts().values,
                    'Percentage': (df['sentiment'].value_counts().values / len(df) * 100).round(2)
                })
                summary_df.to_excel(writer, sheet_name='Sentiment Summary', index=False)
            
            # Sheet 3: Emotion Distribution (if available)
            if 'dominant_emotion' in df.columns:
                emotion_df = pd.DataFrame({
                    'Emotion': df['dominant_emotion'].value_counts().index,
                    'Count': df['dominant_emotion'].value_counts().values,
                    'Percentage': (df['dominant_emotion'].value_counts().values / len(df) * 100).round(2)
                })
                emotion_df.to_excel(writer, sheet_name='Emotion Distribution', index=False)
            
            # Sheet 4: Daily Statistics (if date available)
            if 'date' in df.columns:
                df_copy = df.copy()
                df_copy['date'] = pd.to_datetime(df_copy['date'])
                daily_stats = df_copy.groupby(df_copy['date'].dt.date).agg({
                    'text': 'count',
                    'likes': 'sum' if 'likes' in df.columns else 'count',
                    'retweets': 'sum' if 'retweets' in df.columns else 'count'
                }).reset_index()
                daily_stats.columns = ['Date', 'Tweet Count', 'Total Likes', 'Total Retweets']
                daily_stats.to_excel(writer, sheet_name='Daily Stats', index=False)
            
            # Sheet 5: Top Keywords (if available)
            if 'clean_text' in df.columns:
                from collections import Counter
                import re
                
                all_text = ' '.join(df['clean_text'].astype(str).tolist())
                words = re.findall(r'\b[a-z]{4,}\b', all_text.lower())
                
                stopwords = {'that', 'this', 'with', 'from', 'have', 'been', 'were', 'will'}
                words = [w for w in words if w not in stopwords]
                
                top_words = Counter(words).most_common(50)
                keywords_df = pd.DataFrame(top_words, columns=['Keyword', 'Frequency'])
                keywords_df.to_excel(writer, sheet_name='Top Keywords', index=False)
        
        return filepath
    
    def generate_summary_report(self, df: pd.DataFrame, 
                               model_name: str = None,
                               model_score: float = None) -> str:
        """
        Generate text summary report
        
        Args:
            df: DataFrame with results
            model_name: Name of ML model used
            model_score: Model performance score
            
        Returns:
            Summary text
        """
        report = []
        report.append("=" * 80)
        report.append("SENTIMENT ANALYSIS REPORT")
        report.append("=" * 80)
        report.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append(f"\n{'Dataset Overview':^80}")
        report.append("-" * 80)
        report.append(f"Total Tweets Analyzed: {len(df)}")
        
        if 'sentiment' in df.columns:
            report.append(f"\nSentiment Distribution:")
            for sentiment, count in df['sentiment'].value_counts().items():
                percentage = (count / len(df)) * 100
                report.append(f"  - {sentiment.capitalize()}: {count} ({percentage:.1f}%)")
        
        if 'dominant_emotion' in df.columns:
            report.append(f"\nEmotion Distribution:")
            for emotion, count in df['dominant_emotion'].value_counts().head(5).items():
                percentage = (count / len(df)) * 100
                report.append(f"  - {emotion.capitalize()}: {count} ({percentage:.1f}%)")
        
        if 'date' in df.columns:
            df_copy = df.copy()
            df_copy['date'] = pd.to_datetime(df_copy['date'])
            report.append(f"\nDate Range:")
            report.append(f"  - Start: {df_copy['date'].min()}")
            report.append(f"  - End: {df_copy['date'].max()}")
        
        if model_name and model_score:
            report.append(f"\nModel Information:")
            report.append(f"  - Algorithm: {model_name}")
            report.append(f"  - Performance Score: {model_score:.4f}")
        
        if 'likes' in df.columns:
            report.append(f"\nEngagement Metrics:")
            report.append(f"  - Total Likes: {df['likes'].sum():,}")
            report.append(f"  - Average Likes: {df['likes'].mean():.2f}")
        
        if 'retweets' in df.columns:
            report.append(f"  - Total Retweets: {df['retweets'].sum():,}")
            report.append(f"  - Average Retweets: {df['retweets'].mean():.2f}")
        
        report.append("\n" + "=" * 80)
        
        return "\n".join(report)
    
    def save_summary_report(self, summary: str, filename: str = None) -> str:
        """
        Save summary report to file
        
        Args:
            summary: Summary text
            filename: Output filename
            
        Returns:
            Path to saved file
        """
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'summary_report_{timestamp}.txt'
        
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(summary)
        
        return filepath
    
    def create_report_visualizations(self, df: pd.DataFrame, output_prefix: str = 'report'):
        """
        Create visualizations for report
        
        Args:
            df: DataFrame with data
            output_prefix: Prefix for output files
        """
        # Sentiment distribution
        if 'sentiment' in df.columns:
            plt.figure(figsize=(10, 6))
            sentiment_counts = df['sentiment'].value_counts()
            colors = ['#2ecc71', '#e74c3c', '#95a5a6'][:len(sentiment_counts)]
            plt.bar(sentiment_counts.index, sentiment_counts.values, color=colors)
            plt.title('Sentiment Distribution', fontsize=14, fontweight='bold')
            plt.ylabel('Count')
            plt.savefig(os.path.join(self.output_dir, f'{output_prefix}_sentiment.png'),
                       dpi=300, bbox_inches='tight')
            plt.close()
        
        # Time series (if date available)
        if 'date' in df.columns and 'sentiment' in df.columns:
            df_copy = df.copy()
            df_copy['date'] = pd.to_datetime(df_copy['date'])
            
            daily_sentiment = df_copy.groupby([df_copy['date'].dt.date, 'sentiment']).size().unstack(fill_value=0)
            
            plt.figure(figsize=(12, 6))
            for sentiment in daily_sentiment.columns:
                color = {'positive': '#2ecc71', 'negative': '#e74c3c', 'neutral': '#95a5a6'}.get(sentiment, '#3498db')
                plt.plot(daily_sentiment.index, daily_sentiment[sentiment], 
                        marker='o', label=sentiment.capitalize(), color=color, linewidth=2)
            
            plt.title('Sentiment Over Time', fontsize=14, fontweight='bold')
            plt.xlabel('Date')
            plt.ylabel('Count')
            plt.legend()
            plt.grid(alpha=0.3)
            plt.gcf().autofmt_xdate()
            plt.savefig(os.path.join(self.output_dir, f'{output_prefix}_timeline.png'),
                       dpi=300, bbox_inches='tight')
            plt.close()
