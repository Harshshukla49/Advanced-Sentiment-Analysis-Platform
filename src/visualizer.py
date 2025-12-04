"""
Visualization Module - Twitter Sentiment Analysis
Creates charts, graphs, and wordclouds for sentiment analysis results
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os
from typing import Optional, List, Dict
import logging

# Configure matplotlib
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class SentimentVisualizer:
    """
    A class to create visualizations for sentiment analysis results
    """
    
    def __init__(self, output_dir: str = "visualizations"):
        """
        Initialize the visualizer
        
        Args:
            output_dir: Directory to save visualizations
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Color scheme for sentiments
        self.colors = {
            'positive': '#2ecc71',  # Green
            'negative': '#e74c3c',  # Red
            'neutral': '#95a5a6'    # Gray
        }
    
    def plot_sentiment_distribution_bar(
        self,
        df: pd.DataFrame,
        sentiment_column: str = 'sentiment',
        title: str = 'Sentiment Distribution',
        save_path: Optional[str] = None
    ):
        """
        Create a bar chart showing sentiment distribution
        
        Args:
            df: DataFrame with sentiment data
            sentiment_column: Column name containing sentiments
            title: Chart title
            save_path: Path to save the figure
        """
        logger.info("Creating sentiment distribution bar chart...")
        
        # Count sentiments
        sentiment_counts = df[sentiment_column].value_counts()
        
        # Create figure
        plt.figure(figsize=(10, 6))
        
        # Get colors for each sentiment
        colors = [self.colors.get(sent.lower(), '#3498db') for sent in sentiment_counts.index]
        
        # Create bar chart
        bars = plt.bar(sentiment_counts.index, sentiment_counts.values, color=colors, edgecolor='black', alpha=0.7)
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontsize=12, fontweight='bold')
        
        plt.xlabel('Sentiment', fontsize=12, fontweight='bold')
        plt.ylabel('Number of Tweets', fontsize=12, fontweight='bold')
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xticks(fontsize=11)
        plt.yticks(fontsize=11)
        plt.grid(axis='y', alpha=0.3)
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            full_path = os.path.join(self.output_dir, save_path)
            plt.savefig(full_path, dpi=300, bbox_inches='tight')
            logger.info(f"Bar chart saved to: {full_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_sentiment_pie_chart(
        self,
        df: pd.DataFrame,
        sentiment_column: str = 'sentiment',
        title: str = 'Sentiment Distribution',
        save_path: Optional[str] = None
    ):
        """
        Create a pie chart showing sentiment percentages
        
        Args:
            df: DataFrame with sentiment data
            sentiment_column: Column name containing sentiments
            title: Chart title
            save_path: Path to save the figure
        """
        logger.info("Creating sentiment pie chart...")
        
        # Count sentiments
        sentiment_counts = df[sentiment_column].value_counts()
        
        # Create figure
        plt.figure(figsize=(10, 8))
        
        # Get colors
        colors = [self.colors.get(sent.lower(), '#3498db') for sent in sentiment_counts.index]
        
        # Create pie chart
        wedges, texts, autotexts = plt.pie(
            sentiment_counts.values,
            labels=sentiment_counts.index,
            autopct='%1.1f%%',
            startangle=90,
            colors=colors,
            explode=[0.05] * len(sentiment_counts),
            shadow=True
        )
        
        # Enhance text
        for text in texts:
            text.set_fontsize(12)
            text.set_fontweight('bold')
        
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontsize(11)
            autotext.set_fontweight('bold')
        
        plt.title(title, fontsize=14, fontweight='bold', pad=20)
        
        # Add legend with counts
        legend_labels = [f'{sent}: {count}' for sent, count in zip(sentiment_counts.index, sentiment_counts.values)]
        plt.legend(legend_labels, loc='upper right', fontsize=10)
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            full_path = os.path.join(self.output_dir, save_path)
            plt.savefig(full_path, dpi=300, bbox_inches='tight')
            logger.info(f"Pie chart saved to: {full_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_wordcloud(
        self,
        texts: List[str],
        title: str = 'Word Cloud',
        colormap: str = 'viridis',
        background_color: str = 'white',
        save_path: Optional[str] = None,
        max_words: int = 200
    ):
        """
        Create a word cloud from text data
        
        Args:
            texts: List of text strings
            title: Chart title
            colormap: Matplotlib colormap name
            background_color: Background color
            save_path: Path to save the figure
            max_words: Maximum number of words to display
        """
        logger.info(f"Creating word cloud: {title}...")
        
        # Combine all texts
        combined_text = ' '.join(texts)
        
        if not combined_text.strip():
            logger.warning("No text available for word cloud")
            return
        
        # Create word cloud
        wordcloud = WordCloud(
            width=1200,
            height=600,
            background_color=background_color,
            colormap=colormap,
            max_words=max_words,
            relative_scaling=0.5,
            min_font_size=10
        ).generate(combined_text)
        
        # Create figure
        plt.figure(figsize=(14, 7))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis('off')
        plt.title(title, fontsize=16, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            full_path = os.path.join(self.output_dir, save_path)
            plt.savefig(full_path, dpi=300, bbox_inches='tight')
            logger.info(f"Word cloud saved to: {full_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_sentiment_wordclouds(
        self,
        df: pd.DataFrame,
        text_column: str = 'clean_text',
        sentiment_column: str = 'sentiment'
    ):
        """
        Create separate word clouds for positive and negative sentiments
        
        Args:
            df: DataFrame with text and sentiment data
            text_column: Column containing text
            sentiment_column: Column containing sentiment labels
        """
        # Positive word cloud
        positive_texts = df[df[sentiment_column].str.lower() == 'positive'][text_column].tolist()
        if positive_texts:
            self.create_wordcloud(
                positive_texts,
                title='Most Common Words in Positive Tweets',
                colormap='Greens',
                save_path='wordcloud_positive.png'
            )
        
        # Negative word cloud
        negative_texts = df[df[sentiment_column].str.lower() == 'negative'][text_column].tolist()
        if negative_texts:
            self.create_wordcloud(
                negative_texts,
                title='Most Common Words in Negative Tweets',
                colormap='Reds',
                save_path='wordcloud_negative.png'
            )
        
        # Neutral word cloud (optional)
        neutral_texts = df[df[sentiment_column].str.lower() == 'neutral'][text_column].tolist()
        if neutral_texts:
            self.create_wordcloud(
                neutral_texts,
                title='Most Common Words in Neutral Tweets',
                colormap='Greys',
                save_path='wordcloud_neutral.png'
            )
    
    def plot_confusion_matrix(
        self,
        cm: np.ndarray,
        labels: List[str],
        title: str = 'Confusion Matrix',
        save_path: Optional[str] = None
    ):
        """
        Plot confusion matrix as a heatmap
        
        Args:
            cm: Confusion matrix array
            labels: Class labels
            title: Chart title
            save_path: Path to save the figure
        """
        logger.info("Creating confusion matrix heatmap...")
        
        plt.figure(figsize=(10, 8))
        
        # Create heatmap
        sns.heatmap(
            cm,
            annot=True,
            fmt='d',
            cmap='Blues',
            xticklabels=labels,
            yticklabels=labels,
            cbar_kws={'label': 'Count'},
            square=True,
            linewidths=1,
            linecolor='gray'
        )
        
        plt.xlabel('Predicted Label', fontsize=12, fontweight='bold')
        plt.ylabel('True Label', fontsize=12, fontweight='bold')
        plt.title(title, fontsize=14, fontweight='bold', pad=20)
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            full_path = os.path.join(self.output_dir, save_path)
            plt.savefig(full_path, dpi=300, bbox_inches='tight')
            logger.info(f"Confusion matrix saved to: {full_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_model_comparison(
        self,
        comparison_df: pd.DataFrame,
        title: str = 'Model Performance Comparison',
        save_path: Optional[str] = None
    ):
        """
        Plot model comparison chart
        
        Args:
            comparison_df: DataFrame with model comparison metrics
            title: Chart title
            save_path: Path to save the figure
        """
        logger.info("Creating model comparison chart...")
        
        # Prepare data
        metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Set bar width and positions
        x = np.arange(len(comparison_df))
        width = 0.2
        
        # Plot bars for each metric
        for i, metric in enumerate(metrics):
            offset = width * (i - 1.5)
            ax.bar(x + offset, comparison_df[metric], width, label=metric, alpha=0.8)
        
        # Customize plot
        ax.set_xlabel('Model', fontsize=12, fontweight='bold')
        ax.set_ylabel('Score', fontsize=12, fontweight='bold')
        ax.set_title(title, fontsize=14, fontweight='bold')
        ax.set_xticks(x)
        ax.set_xticklabels(comparison_df['Model'], fontsize=11)
        ax.legend(fontsize=10)
        ax.grid(axis='y', alpha=0.3)
        ax.set_ylim([0, 1.1])
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            full_path = os.path.join(self.output_dir, save_path)
            plt.savefig(full_path, dpi=300, bbox_inches='tight')
            logger.info(f"Model comparison chart saved to: {full_path}")
        else:
            plt.show()
        
        plt.close()
    
    def plot_sentiment_over_time(
        self,
        df: pd.DataFrame,
        date_column: str = 'date',
        sentiment_column: str = 'sentiment',
        title: str = 'Sentiment Trends Over Time',
        save_path: Optional[str] = None
    ):
        """
        Plot sentiment distribution over time
        
        Args:
            df: DataFrame with date and sentiment data
            date_column: Column containing dates
            sentiment_column: Column containing sentiments
            title: Chart title
            save_path: Path to save the figure
        """
        logger.info("Creating sentiment over time chart...")
        
        # Convert to datetime
        df = df.copy()
        df[date_column] = pd.to_datetime(df[date_column])
        
        # Group by date and sentiment
        daily_sentiment = df.groupby([df[date_column].dt.date, sentiment_column]).size().unstack(fill_value=0)
        
        # Create figure
        plt.figure(figsize=(14, 6))
        
        # Plot lines for each sentiment
        for sentiment in daily_sentiment.columns:
            color = self.colors.get(sentiment.lower(), '#3498db')
            plt.plot(daily_sentiment.index, daily_sentiment[sentiment], 
                    marker='o', label=sentiment.capitalize(), color=color, linewidth=2)
        
        plt.xlabel('Date', fontsize=12, fontweight='bold')
        plt.ylabel('Number of Tweets', fontsize=12, fontweight='bold')
        plt.title(title, fontsize=14, fontweight='bold')
        plt.legend(fontsize=11)
        plt.grid(alpha=0.3)
        plt.gcf().autofmt_xdate()
        
        plt.tight_layout()
        
        # Save or show
        if save_path:
            full_path = os.path.join(self.output_dir, save_path)
            plt.savefig(full_path, dpi=300, bbox_inches='tight')
            logger.info(f"Time series chart saved to: {full_path}")
        else:
            plt.show()
        
        plt.close()
    
    def create_all_visualizations(
        self,
        df: pd.DataFrame,
        text_column: str = 'clean_text',
        sentiment_column: str = 'sentiment',
        confusion_matrix: Optional[np.ndarray] = None,
        model_comparison: Optional[pd.DataFrame] = None
    ):
        """
        Create all standard visualizations
        
        Args:
            df: DataFrame with sentiment results
            text_column: Column containing cleaned text
            sentiment_column: Column containing sentiments
            confusion_matrix: Confusion matrix array (optional)
            model_comparison: Model comparison DataFrame (optional)
        """
        logger.info("Creating all visualizations...")
        
        # Sentiment bar chart
        self.plot_sentiment_distribution_bar(
            df, sentiment_column,
            save_path='sentiment_bar_chart.png'
        )
        
        # Sentiment pie chart
        self.plot_sentiment_pie_chart(
            df, sentiment_column,
            save_path='sentiment_pie_chart.png'
        )
        
        # Word clouds
        self.create_sentiment_wordclouds(df, text_column, sentiment_column)
        
        # Confusion matrix (if provided)
        if confusion_matrix is not None:
            labels = sorted(df[sentiment_column].unique())
            self.plot_confusion_matrix(
                confusion_matrix, labels,
                save_path='confusion_matrix.png'
            )
        
        # Model comparison (if provided)
        if model_comparison is not None:
            self.plot_model_comparison(
                model_comparison,
                save_path='model_comparison.png'
            )
        
        # Time series (if date column exists)
        if 'date' in df.columns:
            self.plot_sentiment_over_time(
                df,
                save_path='sentiment_over_time.png'
            )
        
        logger.info("All visualizations created successfully!")


# Example usage
if __name__ == "__main__":
    # Create sample data
    sample_data = {
        'clean_text': [
            'love great amazing', 'terrible bad worst',
            'okay average normal', 'fantastic excellent',
            'horrible disappointing', 'good nice'
        ] * 20,
        'sentiment': [
            'positive', 'negative', 'neutral',
            'positive', 'negative', 'positive'
        ] * 20
    }
    
    df = pd.DataFrame(sample_data)
    
    # Initialize visualizer
    visualizer = SentimentVisualizer()
    
    # Create visualizations
    visualizer.plot_sentiment_distribution_bar(df)
    visualizer.plot_sentiment_pie_chart(df)
    visualizer.create_sentiment_wordclouds(df)
    
    # Sample model comparison
    comparison = pd.DataFrame({
        'Model': ['Logistic Regression', 'SVM', 'Random Forest'],
        'Accuracy': [0.85, 0.87, 0.83],
        'Precision': [0.86, 0.88, 0.84],
        'Recall': [0.82, 0.86, 0.80],
        'F1-Score': [0.84, 0.87, 0.82]
    })
    
    visualizer.plot_model_comparison(comparison)
    
    logger.info("Example visualizations created!")
