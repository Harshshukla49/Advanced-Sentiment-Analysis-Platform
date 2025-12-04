"""
Text Preprocessing Module - Twitter Sentiment Analysis
Handles cleaning and preprocessing of tweet text data
"""

import re
import pandas as pd
import numpy as np
from typing import List, Optional
import logging

# NLP libraries
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

# Try to import spacy (optional)
try:
    import spacy
    SPACY_AVAILABLE = True
    try:
        nlp = spacy.load('en_core_web_sm')
    except OSError:
        SPACY_AVAILABLE = False
        logging.warning("SpaCy model not found. Install with: python -m spacy download en_core_web_sm")
except ImportError:
    SPACY_AVAILABLE = False
    logging.warning("SpaCy not installed. Using NLTK for lemmatization instead.")

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/wordnet')
except LookupError:
    logger.info("Downloading required NLTK data...")
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('omw-1.4', quiet=True)


class TextPreprocessor:
    """
    A class to preprocess and clean tweet text data
    """
    
    def __init__(self, use_spacy: bool = True, remove_stopwords: bool = True):
        """
        Initialize the preprocessor
        
        Args:
            use_spacy: Whether to use SpaCy for lemmatization (falls back to NLTK if unavailable)
            remove_stopwords: Whether to remove stopwords
        """
        self.use_spacy = use_spacy and SPACY_AVAILABLE
        self.remove_stopwords_flag = remove_stopwords
        
        # Initialize NLTK components
        self.stop_words = set(stopwords.words('english'))
        self.lemmatizer = WordNetLemmatizer()
        
        logger.info(f"Preprocessor initialized (SpaCy: {self.use_spacy})")
    
    def remove_urls(self, text: str) -> str:
        """Remove URLs from text"""
        url_pattern = re.compile(r'https?://\S+|www\.\S+')
        return url_pattern.sub('', text)
    
    def remove_mentions(self, text: str) -> str:
        """Remove @mentions from text"""
        mention_pattern = re.compile(r'@\w+')
        return mention_pattern.sub('', text)
    
    def remove_hashtags(self, text: str, keep_text: bool = True) -> str:
        """
        Remove hashtag symbols (optionally keep the text)
        
        Args:
            text: Input text
            keep_text: If True, '#Python' becomes 'Python', if False it's removed
        """
        if keep_text:
            # Keep the text, just remove the # symbol
            return re.sub(r'#(\w+)', r'\1', text)
        else:
            # Remove entire hashtag
            return re.sub(r'#\w+', '', text)
    
    def remove_emojis(self, text: str) -> str:
        """Remove emojis and emoticons from text"""
        # Emoji pattern
        emoji_pattern = re.compile(
            "["
            u"\U0001F600-\U0001F64F"  # emoticons
            u"\U0001F300-\U0001F5FF"  # symbols & pictographs
            u"\U0001F680-\U0001F6FF"  # transport & map symbols
            u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
            u"\U00002702-\U000027B0"
            u"\U000024C2-\U0001F251"
            "]+",
            flags=re.UNICODE
        )
        return emoji_pattern.sub('', text)
    
    def remove_special_characters(self, text: str) -> str:
        """Remove special characters, keep only alphanumeric and spaces"""
        return re.sub(r'[^a-zA-Z0-9\s]', '', text)
    
    def to_lowercase(self, text: str) -> str:
        """Convert text to lowercase"""
        return text.lower()
    
    def remove_extra_whitespace(self, text: str) -> str:
        """Remove extra whitespaces"""
        return ' '.join(text.split())
    
    def remove_numbers(self, text: str) -> str:
        """Remove numbers from text"""
        return re.sub(r'\d+', '', text)
    
    def tokenize(self, text: str) -> List[str]:
        """Tokenize text into words"""
        return word_tokenize(text)
    
    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """Remove stopwords from token list"""
        return [word for word in tokens if word not in self.stop_words]
    
    def lemmatize_nltk(self, tokens: List[str]) -> List[str]:
        """Lemmatize tokens using NLTK"""
        return [self.lemmatizer.lemmatize(token) for token in tokens]
    
    def lemmatize_spacy(self, text: str) -> str:
        """Lemmatize text using SpaCy"""
        doc = nlp(text)
        return ' '.join([token.lemma_ for token in doc])
    
    def clean_text(
        self,
        text: str,
        remove_urls: bool = True,
        remove_mentions: bool = True,
        remove_hashtags: bool = True,
        remove_emojis: bool = True,
        remove_special_chars: bool = True,
        remove_numbers: bool = False,
        lowercase: bool = True,
        tokenize: bool = True,
        remove_stopwords: bool = None,
        lemmatize: bool = True
    ) -> str:
        """
        Apply full text cleaning pipeline
        
        Args:
            text: Input text to clean
            remove_urls: Remove URLs
            remove_mentions: Remove @mentions
            remove_hashtags: Remove hashtag symbols (keep text)
            remove_emojis: Remove emojis
            remove_special_chars: Remove special characters
            remove_numbers: Remove numbers
            lowercase: Convert to lowercase
            tokenize: Tokenize the text
            remove_stopwords: Remove stopwords (uses class default if None)
            lemmatize: Apply lemmatization
        
        Returns:
            Cleaned text string
        """
        if not isinstance(text, str):
            return ""
        
        # Remove URLs
        if remove_urls:
            text = self.remove_urls(text)
        
        # Remove mentions
        if remove_mentions:
            text = self.remove_mentions(text)
        
        # Remove hashtags
        if remove_hashtags:
            text = self.remove_hashtags(text, keep_text=True)
        
        # Remove emojis
        if remove_emojis:
            text = self.remove_emojis(text)
        
        # Remove special characters
        if remove_special_chars:
            text = self.remove_special_characters(text)
        
        # Remove numbers
        if remove_numbers:
            text = self.remove_numbers(text)
        
        # Convert to lowercase
        if lowercase:
            text = self.to_lowercase(text)
        
        # Remove extra whitespace
        text = self.remove_extra_whitespace(text)
        
        # If using SpaCy and lemmatization is enabled
        if lemmatize and self.use_spacy:
            text = self.lemmatize_spacy(text)
            return text
        
        # Otherwise use NLTK pipeline
        if tokenize:
            tokens = self.tokenize(text)
            
            # Remove stopwords
            if remove_stopwords is None:
                remove_stopwords = self.remove_stopwords_flag
            
            if remove_stopwords:
                tokens = self.remove_stopwords(tokens)
            
            # Lemmatize
            if lemmatize:
                tokens = self.lemmatize_nltk(tokens)
            
            # Join back to string
            text = ' '.join(tokens)
        
        return text
    
    def clean_dataframe(
        self,
        df: pd.DataFrame,
        text_column: str = 'text',
        output_column: str = 'clean_text',
        **kwargs
    ) -> pd.DataFrame:
        """
        Clean text in a DataFrame column
        
        Args:
            df: Input DataFrame
            text_column: Name of column containing text to clean
            output_column: Name of column to store cleaned text
            **kwargs: Additional arguments passed to clean_text
        
        Returns:
            DataFrame with cleaned text column added
        """
        logger.info(f"Cleaning {len(df)} texts...")
        
        df = df.copy()
        df[output_column] = df[text_column].apply(lambda x: self.clean_text(x, **kwargs))
        
        # Remove rows with empty cleaned text
        initial_count = len(df)
        df = df[df[output_column].str.strip() != '']
        removed_count = initial_count - len(df)
        
        if removed_count > 0:
            logger.info(f"Removed {removed_count} rows with empty cleaned text")
        
        logger.info(f"Cleaning complete. {len(df)} valid texts remain.")
        
        return df
    
    def get_text_stats(self, df: pd.DataFrame, text_column: str = 'clean_text') -> dict:
        """
        Get statistics about cleaned text
        
        Args:
            df: DataFrame with text data
            text_column: Column name containing text
        
        Returns:
            Dictionary with text statistics
        """
        df['word_count'] = df[text_column].apply(lambda x: len(str(x).split()))
        df['char_count'] = df[text_column].apply(lambda x: len(str(x)))
        
        stats = {
            'total_texts': len(df),
            'avg_words': df['word_count'].mean(),
            'median_words': df['word_count'].median(),
            'max_words': df['word_count'].max(),
            'min_words': df['word_count'].min(),
            'avg_chars': df['char_count'].mean(),
            'total_words': df['word_count'].sum()
        }
        
        # Clean up temporary columns
        df.drop(['word_count', 'char_count'], axis=1, inplace=True)
        
        return stats


# Example usage
if __name__ == "__main__":
    # Initialize preprocessor
    preprocessor = TextPreprocessor(use_spacy=True, remove_stopwords=True)
    
    # Example tweets
    sample_tweets = [
        "I absolutely LOVE the new #Jio5G network! 🚀 Super fast speeds 💨 https://t.co/example",
        "@Flipkart has the WORST customer service ever! 😡 #disappointed",
        "Just watching #Cricket! What an amazing match 🏏 India is playing well 👏",
        "The product quality is okay, nothing special. Average experience with @brandname",
    ]
    
    print("=== Text Cleaning Examples ===\n")
    
    for i, tweet in enumerate(sample_tweets, 1):
        print(f"Original {i}: {tweet}")
        cleaned = preprocessor.clean_text(tweet)
        print(f"Cleaned {i}: {cleaned}")
        print("-" * 80)
    
    # Example with DataFrame
    print("\n=== DataFrame Processing Example ===\n")
    
    df = pd.DataFrame({
        'text': sample_tweets,
        'id': range(1, len(sample_tweets) + 1)
    })
    
    df_cleaned = preprocessor.clean_dataframe(df, text_column='text', output_column='clean_text')
    
    print(df_cleaned[['text', 'clean_text']])
    
    # Get text statistics
    print("\n=== Text Statistics ===\n")
    stats = preprocessor.get_text_stats(df_cleaned)
    for key, value in stats.items():
        print(f"{key}: {value}")
