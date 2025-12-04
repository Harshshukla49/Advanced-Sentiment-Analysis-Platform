"""
Complete Sentiment Analysis Pipeline
Run this script to execute the entire sentiment analysis project
"""

import sys
import os

# Add src directory to path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
if os.path.exists(src_dir):
    sys.path.insert(0, src_dir)
else:
    # If main.py is in root, try current directory
    sys.path.insert(0, current_dir)

from src.data_collector import TwitterDataCollector
from src.preprocessor import TextPreprocessor
from src.model_trainer import SentimentModelTrainer
from src.visualizer import SentimentVisualizer
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def main():
    """
    Main function to run the complete sentiment analysis pipeline
    """
    
    print("="*80)
    print("TWITTER SENTIMENT ANALYSIS PROJECT")
    print("="*80)
    
    # Step 1: Collect Data
    print("\n📥 STEP 1: Collecting Twitter Data...")
    print("-"*80)
    
    collector = TwitterDataCollector(output_dir="data/raw")
    
    # Scrape tweets for multiple keywords
    keywords = ["#Jio5G", "#Cricket", "#Flipkart"]
    df_raw = collector.scrape_multiple_keywords(
        keywords=keywords,
        tweets_per_keyword=300,
        lang="en"
    )
    
    print(f"✅ Collected {len(df_raw)} tweets")
    
    # Save raw data
    raw_filepath = collector.save_tweets(df_raw, "scraped_tweets.csv")
    
    # Display dataset info
    info = collector.get_dataset_info(df_raw)
    print(f"\n📊 Dataset Information:")
    print(f"  - Date Range: {info['date_range']['start']} to {info['date_range']['end']}")
    print(f"  - Unique Users: {info['unique_users']}")
    print(f"  - Total Likes: {info['total_likes']}")
    print(f"  - Avg Retweets: {info['avg_retweets']:.2f}")
    
    # Step 2: Preprocess Data
    print("\n🧹 STEP 2: Preprocessing Text Data...")
    print("-"*80)
    
    preprocessor = TextPreprocessor(use_spacy=False, remove_stopwords=True)
    
    df_clean = preprocessor.clean_dataframe(
        df_raw,
        text_column='text',
        output_column='clean_text'
    )
    
    # Save cleaned data
    clean_filepath = "data/processed/clean_tweets.csv"
    os.makedirs("data/processed", exist_ok=True)
    df_clean.to_csv(clean_filepath, index=False, encoding='utf-8')
    
    print(f"✅ Cleaned {len(df_clean)} tweets")
    print(f"💾 Saved to: {clean_filepath}")
    
    # Get text statistics
    stats = preprocessor.get_text_stats(df_clean)
    print(f"\n📊 Text Statistics:")
    print(f"  - Average words per tweet: {stats['avg_words']:.2f}")
    print(f"  - Total words: {stats['total_words']}")
    
    # Step 3: Load Training Dataset
    print("\n📚 STEP 3: Loading Training Dataset...")
    print("-"*80)
    print("⚠️  Please ensure you have a labeled dataset in data/training/")
    print("    Dataset should have columns: 'text' and 'sentiment'")
    print("    Download from: https://www.kaggle.com/datasets/kazanova/sentiment140")
    
    # For demonstration, create a sample dataset
    # In practice, load your actual Kaggle dataset
    print("\n📝 Creating sample training dataset for demonstration...")
    
    sample_training_data = create_sample_training_data()
    df_train = pd.DataFrame(sample_training_data)
    
    # Clean training data
    df_train_clean = preprocessor.clean_dataframe(
        df_train,
        text_column='text',
        output_column='clean_text'
    )
    
    print(f"✅ Training dataset: {len(df_train_clean)} samples")
    print(f"   Sentiment distribution:\n{df_train_clean['sentiment'].value_counts()}")
    
    # Step 4: Train Models
    print("\n🤖 STEP 4: Training Machine Learning Models...")
    print("-"*80)
    
    trainer = SentimentModelTrainer(model_dir="models")
    
    # Prepare data
    X_train, X_test, y_train, y_test = trainer.prepare_data(
        df_train_clean,
        text_column='clean_text',
        label_column='sentiment'
    )
    
    # Vectorize data
    X_train_tfidf, X_test_tfidf = trainer.vectorize_data(X_train, X_test)
    
    # Train all models
    results = trainer.train_all_models(X_train_tfidf, X_test_tfidf, y_train, y_test)
    
    # Get model comparison
    comparison_df = trainer.get_model_comparison()
    print("\n📊 Model Performance Comparison:")
    print(comparison_df.to_string(index=False))
    
    # Select best model
    best_name, best_model, best_score = trainer.select_best_model(metric='f1_score')
    
    # Save best model
    trainer.save_best_model()
    print(f"\n✅ Best model saved: {best_name}")
    
    # Step 5: Predict Sentiment on Scraped Tweets
    print("\n🔮 STEP 5: Predicting Sentiment on Scraped Tweets...")
    print("-"*80)
    
    predictions = trainer.predict_sentiment(df_clean['clean_text'].tolist())
    df_clean['sentiment'] = predictions
    
    # Save results
    results_filepath = "data/processed/sentiment_results.csv"
    df_clean.to_csv(results_filepath, index=False, encoding='utf-8')
    
    print(f"✅ Predictions complete!")
    print(f"💾 Results saved to: {results_filepath}")
    print(f"\n📊 Sentiment Distribution:")
    print(df_clean['sentiment'].value_counts())
    
    # Step 6: Create Visualizations
    print("\n📈 STEP 6: Creating Visualizations...")
    print("-"*80)
    
    visualizer = SentimentVisualizer(output_dir="visualizations")
    
    # Get confusion matrix for best model
    cm = results[best_name]['confusion_matrix']
    
    # Create all visualizations
    visualizer.create_all_visualizations(
        df_clean,
        text_column='clean_text',
        sentiment_column='sentiment',
        confusion_matrix=cm,
        model_comparison=comparison_df
    )
    
    print("✅ All visualizations created!")
    print("   Check the 'visualizations' folder")
    
    # Final Summary
    print("\n" + "="*80)
    print("🎉 PROJECT COMPLETE!")
    print("="*80)
    print(f"\n📁 Generated Files:")
    print(f"  - Raw Data: {raw_filepath}")
    print(f"  - Clean Data: {clean_filepath}")
    print(f"  - Results: {results_filepath}")
    print(f"  - Model: models/trained_model.pkl")
    print(f"  - Vectorizer: models/tfidf_vectorizer.pkl")
    print(f"  - Visualizations: visualizations/*.png")
    
    print(f"\n🎯 Final Results:")
    print(f"  - Total Tweets Analyzed: {len(df_clean)}")
    print(f"  - Positive: {(df_clean['sentiment']=='positive').sum()} ({(df_clean['sentiment']=='positive').sum()/len(df_clean)*100:.1f}%)")
    print(f"  - Negative: {(df_clean['sentiment']=='negative').sum()} ({(df_clean['sentiment']=='negative').sum()/len(df_clean)*100:.1f}%)")
    print(f"  - Neutral: {(df_clean['sentiment']=='neutral').sum()} ({(df_clean['sentiment']=='neutral').sum()/len(df_clean)*100:.1f}%)")
    print(f"  - Best Model: {best_name}")
    print(f"  - Model F1-Score: {best_score:.4f}")
    
    print("\n✨ Next Steps:")
    print("  1. Review visualizations in the 'visualizations' folder")
    print("  2. Analyze sentiment_results.csv for detailed insights")
    print("  3. Run the Streamlit app: streamlit run app.py")
    
    return df_clean, trainer, visualizer


def create_sample_training_data():
    """
    Create sample training data for demonstration
    In production, load actual dataset from Kaggle
    """
    positive_tweets = [
        "I love this product! It's amazing and works perfectly.",
        "Best purchase ever! Highly recommend to everyone.",
        "Fantastic service! Very happy with the quality.",
        "Excellent experience. Will definitely buy again!",
        "Outstanding! Exceeded all my expectations.",
        "Super fast delivery and great product quality.",
        "Amazing! Worth every penny. Love it!",
        "Brilliant product. Exactly what I needed.",
        "Wonderful experience from start to finish.",
        "Perfect! Could not be happier with this."
    ] * 50
    
    negative_tweets = [
        "Terrible experience. Worst product I've ever bought.",
        "Very disappointed. Complete waste of money.",
        "Awful quality. Do not recommend at all.",
        "Horrible service. Never buying from here again.",
        "Extremely poor quality. Total disaster.",
        "Worst purchase ever. Complete ripoff.",
        "Terrible customer service. Very frustrating.",
        "Disappointing. Did not meet expectations at all.",
        "Bad experience. Product broke immediately.",
        "Horrible! Save your money and avoid this."
    ] * 50
    
    neutral_tweets = [
        "It's okay. Nothing special but works fine.",
        "Average product. Gets the job done.",
        "Normal experience. Nothing to complain about.",
        "It's alright. What you'd expect for the price.",
        "Decent product. Not great but not terrible.",
        "Fair enough. Does what it says.",
        "Acceptable quality. Standard experience.",
        "Regular product. Nothing remarkable.",
        "It's fine. Neither good nor bad.",
        "Standard service. No complaints."
    ] * 50
    
    return {
        'text': positive_tweets + negative_tweets + neutral_tweets,
        'sentiment': ['positive']*len(positive_tweets) + ['negative']*len(negative_tweets) + ['neutral']*len(neutral_tweets)
    }


if __name__ == "__main__":
    # Run the complete pipeline
    df_results, trainer, visualizer = main()
