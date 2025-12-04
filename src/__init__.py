"""
Twitter Sentiment Analysis - Source Package
Author: Data Science Student
Date: December 2025

This package contains modules for Twitter sentiment analysis:
- data_collector: Tweet scraping using SNScrape
- preprocessor: Text cleaning and preprocessing
- model_trainer: ML model training and evaluation
- visualizer: Chart and visualization generation
"""

__version__ = "1.0.0"
__author__ = "Data Science Student"

from .data_collector import TwitterDataCollector
from .preprocessor import TextPreprocessor
from .model_trainer import SentimentModelTrainer
from .visualizer import SentimentVisualizer

__all__ = [
    'TwitterDataCollector',
    'TextPreprocessor',
    'SentimentModelTrainer',
    'SentimentVisualizer'
]
