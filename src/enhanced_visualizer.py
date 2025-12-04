"""
Enhanced Visualization Module
Advanced and interactive visualizations
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from wordcloud import WordCloud
import plotly.graph_objects as go
import plotly.express as px
from typing import List, Dict, Tuple
import os


class EnhancedVisualizer:
    """
    Create advanced visualizations for sentiment analysis
    """
    
    def __init__(self, output_dir: str = 'visualizations'):
        """Initialize enhanced visualizer"""
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Color schemes
        self.sentiment_colors = {
            'positive': '#2ecc71',
            'negative': '#e74c3c',
            'neutral': '#95a5a6'
        }
        
        self.emotion_colors = {
            'joy': '#f1c40f',
            'sadness': '#3498db',
            'anger': '#e74c3c',
            'fear': '#9b59b6',
            'surprise': '#e67e22',
            'neutral': '#95a5a6'
        }
    
    def create_emotion_distribution(self, df: pd.DataFrame, save_path: str = None):
        """Create emotion distribution pie chart"""
        if 'dominant_emotion' not in df.columns:
            return
        
        emotion_counts = df['dominant_emotion'].value_counts()
        
        plt.figure(figsize=(10, 8))
        colors = [self.emotion_colors.get(e, '#95a5a6') for e in emotion_counts.index]
        
        plt.pie(emotion_counts.values, labels=emotion_counts.index,
                autopct='%1.1f%%', colors=colors, startangle=90)
        plt.title('Emotion Distribution', fontsize=16, fontweight='bold', pad=20)
        
        if save_path:
            plt.savefig(os.path.join(self.output_dir, save_path), dpi=300, bbox_inches='tight')
        else:
            plt.show()
        plt.close()
    
    def create_sentiment_heatmap_by_time(self, df: pd.DataFrame, save_path: str = None):
        """Create heatmap of sentiment by day and hour"""
        if 'date' not in df.columns or 'sentiment' not in df.columns:
            return
        
        # Extract hour and day of week
        df_copy = df.copy()
        df_copy['hour'] = pd.to_datetime(df_copy['date']).dt.hour
        df_copy['day_of_week'] = pd.to_datetime(df_copy['date']).dt.day_name()
        
        # Create pivot table
        pivot = df_copy.pivot_table(
            values='sentiment',
            index='day_of_week',
            columns='hour',
            aggfunc='count',
            fill_value=0
        )
        
        # Reorder days
        days_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        pivot = pivot.reindex([d for d in days_order if d in pivot.index])
        
        plt.figure(figsize=(15, 6))
        sns.heatmap(pivot, cmap='YlOrRd', annot=True, fmt='g', cbar_kws={'label': 'Tweet Count'})
        plt.title('Tweet Activity Heatmap by Day and Hour', fontsize=14, fontweight='bold')
        plt.xlabel('Hour of Day', fontsize=12)
        plt.ylabel('Day of Week', fontsize=12)
        
        if save_path:
            plt.savefig(os.path.join(self.output_dir, save_path), dpi=300, bbox_inches='tight')
        else:
            plt.show()
        plt.close()
    
    def create_sentiment_wordclouds(self, df: pd.DataFrame, 
                                   text_column: str = 'clean_text',
                                   sentiment_column: str = 'sentiment'):
        """Create word clouds for each sentiment"""
        for sentiment in df[sentiment_column].unique():
            texts = df[df[sentiment_column] == sentiment][text_column]
            text = ' '.join(texts.astype(str).tolist())
            
            if len(text.strip()) == 0:
                continue
            
            # Create word cloud
            wordcloud = WordCloud(
                width=800,
                height=400,
                background_color='white',
                colormap='viridis' if sentiment == 'positive' else 'Reds' if sentiment == 'negative' else 'Greys',
                max_words=100
            ).generate(text)
            
            plt.figure(figsize=(12, 6))
            plt.imshow(wordcloud, interpolation='bilinear')
            plt.axis('off')
            plt.title(f'{sentiment.capitalize()} Sentiment - Word Cloud', 
                     fontsize=16, fontweight='bold', pad=20)
            
            save_path = f'wordcloud_{sentiment}.png'
            plt.savefig(os.path.join(self.output_dir, save_path), 
                       dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
    
    def create_interactive_sentiment_timeline(self, df: pd.DataFrame, save_path: str = None):
        """Create interactive plotly timeline"""
        if 'date' not in df.columns or 'sentiment' not in df.columns:
            return None
        
        df_copy = df.copy()
        df_copy['date'] = pd.to_datetime(df_copy['date'])
        
        # Group by date and sentiment
        daily_sentiment = df_copy.groupby([df_copy['date'].dt.date, 'sentiment']).size().reset_index(name='count')
        daily_sentiment.columns = ['date', 'sentiment', 'count']
        
        # Create interactive plot
        fig = px.line(daily_sentiment, x='date', y='count', color='sentiment',
                     color_discrete_map=self.sentiment_colors,
                     title='Sentiment Over Time (Interactive)',
                     labels={'count': 'Number of Tweets', 'date': 'Date'})
        
        fig.update_layout(
            hovermode='x unified',
            legend_title_text='Sentiment',
            height=500
        )
        
        if save_path:
            fig.write_html(os.path.join(self.output_dir, save_path))
        
        return fig
    
    def create_engagement_by_sentiment(self, df: pd.DataFrame, save_path: str = None):
        """Create engagement metrics by sentiment"""
        if 'sentiment' not in df.columns:
            return
        
        fig, axes = plt.subplots(1, 3, figsize=(15, 5))
        
        metrics = []
        if 'likes' in df.columns:
            metrics.append(('likes', 'Likes'))
        if 'retweets' in df.columns:
            metrics.append(('retweets', 'Retweets'))
        if 'replies' in df.columns:
            metrics.append(('replies', 'Replies'))
        
        # Use available metrics, up to 3
        for idx, (metric, label) in enumerate(metrics[:3]):
            sentiment_engagement = df.groupby('sentiment')[metric].mean()
            
            colors = [self.sentiment_colors.get(s, '#95a5a6') for s in sentiment_engagement.index]
            axes[idx].bar(sentiment_engagement.index, sentiment_engagement.values, color=colors)
            axes[idx].set_title(f'Average {label} by Sentiment', fontweight='bold')
            axes[idx].set_ylabel(f'Average {label}')
            axes[idx].tick_params(axis='x', rotation=0)
        
        # Hide unused subplots
        for idx in range(len(metrics), 3):
            axes[idx].axis('off')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(os.path.join(self.output_dir, save_path), dpi=300, bbox_inches='tight')
        else:
            plt.show()
        plt.close()
    
    def create_topic_visualization(self, topics: List[List[str]], save_path: str = None):
        """Visualize topics from topic modeling"""
        if not topics:
            return
        
        n_topics = len(topics)
        fig, axes = plt.subplots(1, min(n_topics, 5), figsize=(15, 3))
        
        if n_topics == 1:
            axes = [axes]
        
        for idx, (ax, topic_words) in enumerate(zip(axes, topics[:5])):
            # Create word cloud for topic
            text = ' '.join(topic_words)
            wordcloud = WordCloud(
                width=300,
                height=300,
                background_color='white',
                colormap='tab10'
            ).generate(text)
            
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            ax.set_title(f'Topic {idx + 1}', fontweight='bold')
        
        plt.suptitle('Topic Modeling Results', fontsize=14, fontweight='bold', y=1.02)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(os.path.join(self.output_dir, save_path), dpi=300, bbox_inches='tight')
        else:
            plt.show()
        plt.close()
    
    def create_sentiment_gauge(self, sentiment_score: float, save_path: str = None):
        """Create gauge chart for overall sentiment score"""
        fig = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=sentiment_score,
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': "Overall Sentiment Score", 'font': {'size': 24}},
            delta={'reference': 0, 'increasing': {'color': "green"}},
            gauge={
                'axis': {'range': [-1, 1], 'tickwidth': 1, 'tickcolor': "darkblue"},
                'bar': {'color': "darkblue"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [-1, -0.3], 'color': '#ffcccc'},
                    {'range': [-0.3, 0.3], 'color': '#ffffcc'},
                    {'range': [0.3, 1], 'color': '#ccffcc'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': sentiment_score
                }
            }
        ))
        
        fig.update_layout(height=400)
        
        if save_path:
            fig.write_html(os.path.join(self.output_dir, save_path))
        
        return fig
    
    def create_hashtag_network(self, hashtags: List[Tuple[str, int]], save_path: str = None):
        """Create hashtag frequency chart"""
        if not hashtags:
            return
        
        hashtags_df = pd.DataFrame(hashtags[:15], columns=['hashtag', 'count'])
        
        plt.figure(figsize=(12, 6))
        colors = plt.cm.viridis(np.linspace(0, 1, len(hashtags_df)))
        
        plt.barh(hashtags_df['hashtag'], hashtags_df['count'], color=colors)
        plt.xlabel('Frequency', fontsize=12, fontweight='bold')
        plt.ylabel('Hashtag', fontsize=12, fontweight='bold')
        plt.title('Top Hashtags', fontsize=14, fontweight='bold')
        plt.gca().invert_yaxis()
        
        if save_path:
            plt.savefig(os.path.join(self.output_dir, save_path), dpi=300, bbox_inches='tight')
        else:
            plt.show()
        plt.close()
