"""
Demo Script - Showcase All Enhanced Features
Run this to see all new capabilities in action
"""

import pandas as pd
import sys
import os

# Add src to path
sys.path.append('src')

from src.emotion_detector import EmotionDetector
from src.advanced_analytics import AdvancedAnalytics
from src.enhanced_visualizer import EnhancedVisualizer
from src.report_generator import ReportGenerator
from src.database import SentimentDatabase

print("="*80)
print("🚀 ADVANCED SENTIMENT ANALYSIS PLATFORM - FEATURE DEMO")
print("="*80)

# Sample texts for demonstration
demo_texts = [
    "I absolutely love this product! It's amazing and exceeded all my expectations!",
    "Terrible experience. Very disappointed with the service.",
    "It's okay, nothing special but works fine.",
    "This is the worst thing I've ever purchased. Total waste of money!",
    "Wow! I'm so surprised by how great this is. Fantastic!",
    "Feeling sad and upset about this situation.",
    "I'm extremely angry about the poor quality!",
    "This makes me so happy and joyful!",
    "I'm worried and concerned about the future.",
    "Pretty average experience overall."
]

print("\n📝 Demo Texts:")
for i, text in enumerate(demo_texts[:5], 1):
    print(f"  {i}. {text}")
print(f"  ... and {len(demo_texts)-5} more")

# ========== 1. EMOTION DETECTION ==========
print("\n" + "="*80)
print("1️⃣  EMOTION DETECTION DEMO")
print("="*80)

detector = EmotionDetector()

for i, text in enumerate(demo_texts[:3], 1):
    print(f"\n📝 Text {i}: \"{text}\"")
    
    emotions = detector.detect_emotions(text)
    dominant, confidence = detector.get_dominant_emotion(text)
    
    print(f"   Dominant Emotion: {dominant.upper()} (confidence: {confidence:.2f})")
    print(f"   Emotion Scores:")
    for emotion, score in sorted(emotions.items(), key=lambda x: x[1], reverse=True):
        if score > 0:
            print(f"     - {emotion}: {score:.2f}")

# Create DataFrame for further analysis
df = pd.DataFrame({
    'text': demo_texts,
    'clean_text': demo_texts  # Simplified for demo
})

# Add emotion analysis
df = detector.analyze_dataframe(df, 'text')
print(f"\n✅ Analyzed {len(df)} texts with emotion detection")
print(f"\n📊 Emotion Distribution:")
print(df['dominant_emotion'].value_counts())

# ========== 2. ADVANCED ANALYTICS ==========
print("\n" + "="*80)
print("2️⃣  ADVANCED ANALYTICS DEMO")
print("="*80)

analytics = AdvancedAnalytics(n_topics=3, n_clusters=2)

# Extract keywords
print("\n🔑 Top Keywords:")
keywords = analytics.extract_keywords(demo_texts, top_n=10)
for word, count in keywords[:10]:
    print(f"   {word}: {count}")

# Topic modeling (needs more texts for meaningful results)
extended_texts = demo_texts * 10  # Replicate for demo
print("\n🎯 Topic Modeling (LDA):")
topics = analytics.extract_topics_lda(extended_texts, n_words=5)
for i, topic_words in enumerate(topics, 1):
    print(f"   Topic {i}: {', '.join(topic_words)}")

# Clustering
print("\n🔄 Text Clustering:")
labels = analytics.cluster_texts(extended_texts)
print(f"   Created {analytics.n_clusters} clusters")
print(f"   Cluster distribution: {pd.Series(labels).value_counts().to_dict()}")

# ========== 3. ENHANCED VISUALIZATIONS ==========
print("\n" + "="*80)
print("3️⃣  ENHANCED VISUALIZATIONS DEMO")
print("="*80)

visualizer = EnhancedVisualizer(output_dir='visualizations/demo')

# Add mock sentiment for visualization
df['sentiment'] = ['positive', 'negative', 'neutral', 'negative', 'positive', 
                  'neutral', 'negative', 'positive', 'negative', 'neutral']

print("\n📊 Creating Visualizations...")

# Emotion distribution
visualizer.create_emotion_distribution(df, 'emotion_distribution_demo.png')
print("   ✅ Emotion distribution pie chart")

# Sentiment word clouds
visualizer.create_sentiment_wordclouds(df, 'text', 'sentiment')
print("   ✅ Word clouds by sentiment (3 images)")

# Hashtag visualization (using demo hashtags)
demo_hashtags = [('#AI', 45), ('#MachineLearning', 38), ('#DataScience', 32),
                ('#Python', 28), ('#NLP', 25), ('#Sentiment', 22)]
visualizer.create_hashtag_network(demo_hashtags, 'hashtag_analysis_demo.png')
print("   ✅ Hashtag frequency chart")

print("\n💾 Visualizations saved to: visualizations/demo/")

# ========== 4. REPORT GENERATION ==========
print("\n" + "="*80)
print("4️⃣  REPORT GENERATION DEMO")
print("="*80)

report_gen = ReportGenerator(output_dir='reports')

# Add date for time series
from datetime import datetime, timedelta
df['date'] = [datetime.now() - timedelta(days=i) for i in range(len(df))]
df['likes'] = [50, 20, 35, 15, 60, 30, 10, 55, 25, 40]
df['retweets'] = [10, 5, 8, 3, 15, 7, 2, 12, 6, 9]

print("\n📄 Generating Reports...")

# Excel report
excel_path = report_gen.generate_excel_report(df, {}, 'demo_report.xlsx')
print(f"   ✅ Excel report: {excel_path}")

# Summary report
summary = report_gen.generate_summary_report(
    df,
    model_name="Logistic Regression",
    model_score=1.0
)
print("\n📋 Summary Report Preview:")
print(summary[:500] + "...\n")

summary_path = report_gen.save_summary_report(summary, 'demo_summary.txt')
print(f"   ✅ Summary report: {summary_path}")

# ========== 5. DATABASE INTEGRATION ==========
print("\n" + "="*80)
print("5️⃣  DATABASE INTEGRATION DEMO")
print("="*80)

db = SentimentDatabase(db_path='data/demo_sentiment.db')

print("\n💾 Creating Analysis Run...")
run_id = db.create_analysis_run(
    run_name="Feature Demo Run",
    total_tweets=len(df),
    model_name="Logistic Regression",
    model_score=1.0,
    notes="Demonstrating all enhanced features"
)
print(f"   ✅ Created run ID: {run_id}")

print("\n💾 Storing Tweets in Database...")
count = db.insert_dataframe(run_id, df)
print(f"   ✅ Inserted {count} tweets")

print("\n📊 Retrieving Statistics...")
stats = db.get_statistics(run_id)
print(f"   Total Tweets: {stats['total_tweets']}")
print(f"   Sentiment Distribution: {stats['sentiment_distribution']}")
print(f"   Average Confidence: {stats['avg_confidence']:.2f}")
print(f"   Total Likes: {stats['total_likes']}")
print(f"   Total Retweets: {stats['total_retweets']}")

print("\n📋 All Analysis Runs:")
runs = db.get_analysis_runs()
print(runs.to_string(index=False))

# ========== SUMMARY ==========
print("\n" + "="*80)
print("✨ FEATURE DEMO COMPLETE!")
print("="*80)

print("\n📁 Generated Files:")
print("   📊 Visualizations: visualizations/demo/")
print("   📄 Reports: reports/")
print("   💾 Database: data/demo_sentiment.db")

print("\n🎯 Next Steps:")
print("   1. Run enhanced Streamlit app:")
print("      streamlit run app_enhanced.py")
print("\n   2. Start REST API:")
print("      python api.py")
print("\n   3. View generated files:")
print("      - Excel report: reports/demo_report.xlsx")
print("      - Summary: reports/demo_summary.txt")
print("      - Visualizations: visualizations/demo/*.png")

print("\n" + "="*80)
print("🚀 All Enhanced Features Successfully Demonstrated!")
print("="*80)
