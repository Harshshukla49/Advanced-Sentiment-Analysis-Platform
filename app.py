"""
Streamlit Web Application for Twitter Sentiment Analysis
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import sys
import os
from datetime import datetime, timedelta
import pickle
import matplotlib.pyplot as plt

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.data_collector import TwitterDataCollector
from src.preprocessor import TextPreprocessor
from src.model_trainer import SentimentModelTrainer
from src.visualizer import SentimentVisualizer

# Page configuration
st.set_page_config(
    page_title="Twitter Sentiment Analyzer",
    page_icon="🐦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1DA1F2;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Session state initialization
if 'analyzed_data' not in st.session_state:
    st.session_state.analyzed_data = None
if 'model_loaded' not in st.session_state:
    st.session_state.model_loaded = False


@st.cache_resource
def load_model():
    """Load the trained model and vectorizer"""
    try:
        trainer = SentimentModelTrainer(model_dir="models")
        trainer.best_model = trainer.load_model("trained_model.pkl")
        trainer.vectorizer = trainer.load_vectorizer("tfidf_vectorizer.pkl")
        return trainer
    except FileNotFoundError:
        return None


def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 class="main-header">🐦 Twitter Sentiment Analyzer</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    st.sidebar.title("⚙️ Configuration")
    st.sidebar.markdown("### Analysis Settings")
    
    # Input fields
    keyword = st.sidebar.text_input(
        "🔍 Enter Keyword or Hashtag",
        placeholder="e.g., #Jio5G, #Cricket, @Flipkart",
        help="Enter a topic, hashtag, or brand name to analyze"
    )
    
    max_tweets = st.sidebar.slider(
        "📊 Number of Tweets",
        min_value=50,
        max_value=1000,
        value=200,
        step=50,
        help="More tweets = more accurate but slower"
    )
    
    days_back = st.sidebar.slider(
        "📅 Time Period (Days)",
        min_value=1,
        max_value=30,
        value=7,
        help="Analyze tweets from the past N days"
    )
    
    st.sidebar.markdown("---")
    
    # Analyze button
    analyze_button = st.sidebar.button("🚀 Analyze Sentiment", type="primary", use_container_width=True)
    
    # Main content area
    col1, col2, col3 = st.columns([1, 1, 1])
    
    # Model status
    with col1:
        trainer = load_model()
        if trainer:
            st.success("✅ Model Loaded")
        else:
            st.error("❌ Model Not Found")
            st.info("Please train a model first by running: python main.py")
            return
    
    with col2:
        st.info(f"🔧 Model Type: ML Classifier")
    
    with col3:
        st.info(f"🎯 Classes: Positive, Negative, Neutral")
    
    st.markdown("---")
    
    # Analysis section
    if analyze_button and keyword:
        
        with st.spinner(f"🔍 Scraping tweets for '{keyword}'..."):
            # Collect data
            collector = TwitterDataCollector(output_dir="data/raw")
            
            try:
                df_raw = collector.get_trending_tweets(
                    keyword=keyword,
                    days_back=days_back,
                    max_tweets=max_tweets
                )
                
                st.success(f"✅ Collected {len(df_raw)} tweets")
                
            except Exception as e:
                st.error(f"❌ Error collecting tweets: {str(e)}")
                st.info("💡 Tip: Try a different keyword or reduce the number of tweets")
                return
        
        with st.spinner("🧹 Cleaning text data..."):
            # Preprocess data
            preprocessor = TextPreprocessor(use_spacy=False, remove_stopwords=True)
            df_clean = preprocessor.clean_dataframe(
                df_raw,
                text_column='text',
                output_column='clean_text'
            )
        
        with st.spinner("🤖 Predicting sentiment..."):
            # Predict sentiment
            predictions = trainer.predict_sentiment(df_clean['clean_text'].tolist())
            df_clean['sentiment'] = predictions
            
            st.session_state.analyzed_data = df_clean
        
        st.success("🎉 Analysis Complete!")
    
    # Display results
    if st.session_state.analyzed_data is not None:
        df = st.session_state.analyzed_data
        
        st.markdown("## 📊 Analysis Results")
        
        # Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        total_tweets = len(df)
        positive_count = (df['sentiment'] == 'positive').sum()
        negative_count = (df['sentiment'] == 'negative').sum()
        neutral_count = (df['sentiment'] == 'neutral').sum()
        
        with col1:
            st.metric("📝 Total Tweets", total_tweets)
        
        with col2:
            st.metric("😊 Positive", positive_count, 
                     delta=f"{positive_count/total_tweets*100:.1f}%")
        
        with col3:
            st.metric("😞 Negative", negative_count,
                     delta=f"{negative_count/total_tweets*100:.1f}%",
                     delta_color="inverse")
        
        with col4:
            st.metric("😐 Neutral", neutral_count,
                     delta=f"{neutral_count/total_tweets*100:.1f}%")
        
        st.markdown("---")
        
        # Visualizations
        tab1, tab2, tab3, tab4 = st.tabs(["📊 Charts", "☁️ Word Clouds", "📋 Data Table", "💾 Export"])
        
        with tab1:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Sentiment Distribution")
                sentiment_counts = df['sentiment'].value_counts()
                st.bar_chart(sentiment_counts)
            
            with col2:
                st.markdown("### Sentiment Percentage")
                fig, ax = plt.subplots(figsize=(8, 6))
                colors = ['#2ecc71', '#e74c3c', '#95a5a6']
                sentiment_counts.plot(kind='pie', autopct='%1.1f%%', 
                                     colors=colors, ax=ax)
                ax.set_ylabel('')
                st.pyplot(fig)
        
        with tab2:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Positive Tweets Word Cloud")
                positive_text = ' '.join(df[df['sentiment']=='positive']['clean_text'].tolist())
                
                if positive_text.strip():
                    from wordcloud import WordCloud
                    wordcloud = WordCloud(width=600, height=400, 
                                        background_color='white',
                                        colormap='Greens').generate(positive_text)
                    
                    fig, ax = plt.subplots(figsize=(10, 6))
                    ax.imshow(wordcloud, interpolation='bilinear')
                    ax.axis('off')
                    st.pyplot(fig)
                else:
                    st.info("No positive tweets to display")
            
            with col2:
                st.markdown("### Negative Tweets Word Cloud")
                negative_text = ' '.join(df[df['sentiment']=='negative']['clean_text'].tolist())
                
                if negative_text.strip():
                    wordcloud = WordCloud(width=600, height=400,
                                        background_color='white',
                                        colormap='Reds').generate(negative_text)
                    
                    fig, ax = plt.subplots(figsize=(10, 6))
                    ax.imshow(wordcloud, interpolation='bilinear')
                    ax.axis('off')
                    st.pyplot(fig)
                else:
                    st.info("No negative tweets to display")
        
        with tab3:
            st.markdown("### Sample Tweets by Sentiment")
            
            sentiment_filter = st.selectbox(
                "Filter by Sentiment:",
                ["All", "Positive", "Negative", "Neutral"]
            )
            
            if sentiment_filter == "All":
                display_df = df
            else:
                display_df = df[df['sentiment'] == sentiment_filter.lower()]
            
            # Display table
            st.dataframe(
                display_df[['date', 'text', 'sentiment', 'likes', 'retweets']].head(50),
                use_container_width=True
            )
        
        with tab4:
            st.markdown("### Download Results")
            
            col1, col2 = st.columns(2)
            
            with col1:
                csv = df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="📥 Download Full Results (CSV)",
                    data=csv,
                    file_name=f"sentiment_analysis_{keyword}_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            
            with col2:
                summary = {
                    'Keyword': [keyword],
                    'Total Tweets': [total_tweets],
                    'Positive': [positive_count],
                    'Negative': [negative_count],
                    'Neutral': [neutral_count],
                    'Analysis Date': [datetime.now().strftime('%Y-%m-%d %H:%M')]
                }
                summary_df = pd.DataFrame(summary)
                summary_csv = summary_df.to_csv(index=False).encode('utf-8')
                
                st.download_button(
                    label="📥 Download Summary (CSV)",
                    data=summary_csv,
                    file_name=f"summary_{keyword}_{datetime.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>🎓 Data Science Minor Project - Twitter Sentiment Analysis</p>
        <p>Built with ❤️ using Python, Scikit-Learn, and Streamlit</p>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
