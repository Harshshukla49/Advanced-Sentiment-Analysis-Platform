"""
Enhanced Streamlit Web Application for Twitter Sentiment Analysis
Run with: streamlit run app_enhanced.py
"""

import streamlit as st
import pandas as pd
import sys
import os
from datetime import datetime
import joblib
import plotly.express as px
import plotly.graph_objects as go

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.preprocessor import TextPreprocessor
from src.emotion_detector import EmotionDetector
from src.advanced_analytics import AdvancedAnalytics
from src.enhanced_visualizer import EnhancedVisualizer
from src.report_generator import ReportGenerator

# Page configuration
st.set_page_config(
    page_title="Advanced Sentiment Analyzer",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        font-weight: bold;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 1rem;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .stButton>button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
        border-radius: 0.5rem;
        padding: 0.5rem 2rem;
        border: none;
    }
    .sentiment-positive {
        color: #2ecc71;
        font-weight: bold;
    }
    .sentiment-negative {
        color: #e74c3c;
        font-weight: bold;
    }
    .sentiment-neutral {
        color: #95a5a6;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize components
@st.cache_resource
def load_models():
    """Load trained models"""
    try:
        model_path = 'models/trained_model.pkl'
        vectorizer_path = 'models/tfidf_vectorizer.pkl'
        
        if not os.path.exists(model_path) or not os.path.exists(vectorizer_path):
            return None, None, "Models not found. Please train models first by running: python main.py"
        
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        return model, vectorizer, None
    except Exception as e:
        return None, None, f"Error loading models: {str(e)}"

@st.cache_resource
def initialize_components():
    """Initialize analysis components"""
    preprocessor = TextPreprocessor(use_spacy=False, remove_stopwords=True)
    emotion_detector = EmotionDetector()
    analytics = AdvancedAnalytics(n_topics=5, n_clusters=3)
    visualizer = EnhancedVisualizer()
    report_gen = ReportGenerator()
    return preprocessor, emotion_detector, analytics, visualizer, report_gen

def predict_sentiment(text, model, vectorizer, preprocessor):
    """Predict sentiment for text"""
    clean_text = preprocessor.clean_text(text)
    text_vector = vectorizer.transform([clean_text])
    prediction = model.predict(text_vector)[0]
    probabilities = model.predict_proba(text_vector)[0]
    
    prob_dict = {cls: prob for cls, prob in zip(model.classes_, probabilities)}
    
    return prediction, max(probabilities), prob_dict, clean_text

def main():
    """Main application"""
    
    # Header
    st.markdown('<h1 class="main-header">🚀 Advanced Sentiment Analysis Platform</h1>', 
                unsafe_allow_html=True)
    
    # Load models and components
    model, vectorizer, error = load_models()
    
    if error:
        st.error(f"❌ {error}")
        st.info("💡 Run `python main.py` to train the models first.")
        return
    
    preprocessor, emotion_detector, analytics, visualizer, report_gen = initialize_components()
    
    # Sidebar
    st.sidebar.title("🎛️ Navigation")
    page = st.sidebar.radio(
        "Select a feature:",
        ["🏠 Home", "🔮 Live Predictor", "📊 Batch Analysis", "📈 Advanced Analytics", 
         "📁 Load Dataset", "📄 Export Reports", "📚 About"]
    )
    
    # Dark mode toggle
    dark_mode = st.sidebar.checkbox("🌙 Dark Mode")
    
    # ========== HOME PAGE ==========
    if page == "🏠 Home":
        st.subheader("Welcome to Advanced Sentiment Analysis Platform")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            ### 🔮 Features
            - Real-time sentiment prediction
            - Emotion detection (6 emotions)
            - Topic modeling & clustering
            - Interactive visualizations
            - Export to Excel/PDF
            """)
        
        with col2:
            st.markdown("""
            ### 🎯 Capabilities
            - Multi-class sentiment analysis
            - Batch processing
            - Advanced NLP analytics
            - Engagement correlation
            - Sentiment drivers identification
            """)
        
        with col3:
            st.markdown("""
            ### 📊 Analytics
            - Word clouds by sentiment
            - Emotion distribution
            - Time series analysis
            - Hashtag trending
            - Topic visualization
            """)
        
        st.divider()
        
        # Quick stats
        st.subheader("🎓 Model Information")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Model Type", "Logistic Regression", help="Machine Learning Algorithm")
        with col2:
            st.metric("Features", "TF-IDF", help="Text Vectorization Method")
        with col3:
            st.metric("Classes", "3", help="Positive, Negative, Neutral")
        with col4:
            st.metric("Status", "✅ Ready", help="Model Loaded Successfully")
    
    # ========== LIVE PREDICTOR ==========
    elif page == "🔮 Live Predictor":
        st.subheader("🔮 Real-Time Sentiment Prediction")
        
        st.markdown("Enter text below to get instant sentiment analysis with emotion detection:")
        
        # Input
        user_text = st.text_area(
            "Enter your text:",
            height=150,
            placeholder="Type or paste your text here... (tweet, review, comment, etc.)"
        )
        
        col1, col2, col3 = st.columns([1, 1, 2])
        
        with col1:
            analyze_btn = st.button("🚀 Analyze", type="primary", use_container_width=True)
        with col2:
            clear_btn = st.button("🗑️ Clear", use_container_width=True)
        
        if clear_btn:
            st.rerun()
        
        if analyze_btn and user_text.strip():
            with st.spinner("Analyzing..."):
                # Sentiment prediction
                sentiment, confidence, prob_dict, clean_text = predict_sentiment(
                    user_text, model, vectorizer, preprocessor
                )
                
                # Emotion detection
                emotions = emotion_detector.detect_emotions(user_text)
                dominant_emotion, emotion_conf = emotion_detector.get_dominant_emotion(user_text)
                
                # Display results
                st.divider()
                
                # Sentiment Result
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.markdown("### 🎯 Sentiment Analysis")
                    
                    sentiment_class = f"sentiment-{sentiment}"
                    st.markdown(f'<p style="font-size: 2rem;" class="{sentiment_class}">● {sentiment.upper()}</p>', 
                               unsafe_allow_html=True)
                    
                    st.metric("Confidence", f"{confidence*100:.1f}%")
                    
                    # Probability bars
                    st.markdown("**Probability Distribution:**")
                    for sent, prob in sorted(prob_dict.items(), key=lambda x: x[1], reverse=True):
                        color = {'positive': '#2ecc71', 'negative': '#e74c3c', 'neutral': '#95a5a6'}.get(sent, '#3498db')
                        st.markdown(f"**{sent.capitalize()}:** {prob*100:.1f}%")
                        st.progress(prob)
                
                with col2:
                    st.markdown("### 😊 Emotion Detection")
                    
                    emotion_colors = {
                        'joy': '💛', 'sadness': '💙', 'anger': '❤️',
                        'fear': '💜', 'surprise': '🧡', 'neutral': '🤍'
                    }
                    
                    st.markdown(f'<p style="font-size: 2rem;">{emotion_colors.get(dominant_emotion, "🤍")} {dominant_emotion.upper()}</p>', 
                               unsafe_allow_html=True)
                    
                    st.markdown("**Emotion Scores:**")
                    for emotion, score in sorted(emotions.items(), key=lambda x: x[1], reverse=True):
                        if score > 0:
                            st.markdown(f"{emotion_colors.get(emotion, '⚪')} {emotion.capitalize()}: {score*100:.0f}%")
                
                # Text Statistics
                st.divider()
                col1, col2, col3, col4 = st.columns(4)
                
                words = clean_text.split()
                
                with col1:
                    st.metric("Characters", len(user_text))
                with col2:
                    st.metric("Words", len(words))
                with col3:
                    st.metric("Cleaned Words", len(words))
                with col4:
                    st.metric("Avg Word Length", f"{np.mean([len(w) for w in words]):.1f}")
                
                # Show cleaned text
                with st.expander("📝 View Cleaned Text"):
                    st.code(clean_text)
    
    # ========== BATCH ANALYSIS ==========
    elif page == "📊 Batch Analysis":
        st.subheader("📊 Batch Text Analysis")
        
        st.markdown("Analyze multiple texts at once:")
        
        # Input method
        input_method = st.radio("Choose input method:", ["Text Area", "Upload CSV"])
        
        if input_method == "Text Area":
            texts_input = st.text_area(
                "Enter texts (one per line):",
                height=200,
                placeholder="Text 1\nText 2\nText 3\n..."
            )
            
            if st.button("🚀 Analyze Batch", type="primary"):
                if texts_input.strip():
                    texts = [t.strip() for t in texts_input.split('\n') if t.strip()]
                    
                    with st.spinner(f"Analyzing {len(texts)} texts..."):
                        results = []
                        
                        for i, text in enumerate(texts):
                            sentiment, confidence, prob_dict, clean_text = predict_sentiment(
                                text, model, vectorizer, preprocessor
                            )
                            emotions = emotion_detector.detect_emotions(text)
                            dominant_emotion, _ = emotion_detector.get_dominant_emotion(text)
                            
                            results.append({
                                'ID': i+1,
                                'Text': text[:100] + '...' if len(text) > 100 else text,
                                'Sentiment': sentiment,
                                'Confidence': f"{confidence*100:.1f}%",
                                'Emotion': dominant_emotion,
                                'Word Count': len(clean_text.split())
                            })
                        
                        df_results = pd.DataFrame(results)
                        
                        # Display results
                        st.success(f"✅ Analyzed {len(texts)} texts successfully!")
                        
                        # Summary metrics
                        col1, col2, col3 = st.columns(3)
                        
                        sentiment_counts = pd.Series([r['Sentiment'] for r in results]).value_counts()
                        
                        with col1:
                            st.metric("Positive", sentiment_counts.get('positive', 0))
                        with col2:
                            st.metric("Negative", sentiment_counts.get('negative', 0))
                        with col3:
                            st.metric("Neutral", sentiment_counts.get('neutral', 0))
                        
                        # Results table
                        st.dataframe(df_results, use_container_width=True)
                        
                        # Download button
                        csv = df_results.to_csv(index=False)
                        st.download_button(
                            "📥 Download Results (CSV)",
                            csv,
                            "batch_analysis_results.csv",
                            "text/csv",
                            use_container_width=True
                        )
        
        else:  # Upload CSV
            uploaded_file = st.file_uploader("Upload CSV file", type=['csv'])
            
            if uploaded_file:
                df_upload = pd.read_csv(uploaded_file)
                st.write("Preview:", df_upload.head())
                
                text_column = st.selectbox("Select text column:", df_upload.columns)
                
                if st.button("🚀 Analyze Dataset", type="primary"):
                    with st.spinner("Processing..."):
                        texts = df_upload[text_column].astype(str).tolist()
                        
                        sentiments = []
                        confidences = []
                        emotions_list = []
                        
                        progress_bar = st.progress(0)
                        
                        for i, text in enumerate(texts):
                            sentiment, confidence, _, _ = predict_sentiment(
                                text, model, vectorizer, preprocessor
                            )
                            dominant_emotion, _ = emotion_detector.get_dominant_emotion(text)
                            
                            sentiments.append(sentiment)
                            confidences.append(confidence)
                            emotions_list.append(dominant_emotion)
                            
                            progress_bar.progress((i + 1) / len(texts))
                        
                        df_upload['sentiment'] = sentiments
                        df_upload['confidence'] = confidences
                        df_upload['emotion'] = emotions_list
                        
                        st.success("✅ Analysis complete!")
                        
                        # Display results
                        st.dataframe(df_upload, use_container_width=True)
                        
                        # Download
                        csv = df_upload.to_csv(index=False)
                        st.download_button(
                            "📥 Download Results",
                            csv,
                            "analyzed_data.csv",
                            "text/csv"
                        )
    
    # ========== ADVANCED ANALYTICS ==========
    elif page == "📈 Advanced Analytics":
        st.subheader("📈 Advanced Analytics & Insights")
        
        # Load existing results if available
        results_path = 'data/processed/sentiment_results.csv'
        
        if os.path.exists(results_path):
            df = pd.read_csv(results_path)
            
            st.success(f"✅ Loaded {len(df)} analyzed tweets")
            
            # Add emotions if not present
            if 'dominant_emotion' not in df.columns:
                with st.spinner("Adding emotion analysis..."):
                    df = emotion_detector.analyze_dataframe(df, 'clean_text')
            
            # Analytics options
            analytics_type = st.selectbox(
                "Select Analytics:",
                ["Overview", "Topic Modeling", "Keyword Analysis", "Emotion Analysis", "Time Series"]
            )
            
            if analytics_type == "Overview":
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Total Tweets", len(df))
                with col2:
                    pos_pct = (df['sentiment'] == 'positive').sum() / len(df) * 100
                    st.metric("Positive %", f"{pos_pct:.1f}%")
                with col3:
                    neg_pct = (df['sentiment'] == 'negative').sum() / len(df) * 100
                    st.metric("Negative %", f"{neg_pct:.1f}%")
                with col4:
                    sentiment_score = analytics.get_overall_sentiment_score(df)
                    st.metric("Sentiment Score", f"{sentiment_score:.2f}")
                
                # Visualizations
                col1, col2 = st.columns(2)
                
                with col1:
                    # Sentiment distribution
                    fig = px.pie(df, names='sentiment', title='Sentiment Distribution',
                                color='sentiment',
                                color_discrete_map={'positive': '#2ecc71', 
                                                   'negative': '#e74c3c', 
                                                   'neutral': '#95a5a6'})
                    st.plotly_chart(fig, use_container_width=True)
                
                with col2:
                    # Emotion distribution
                    if 'dominant_emotion' in df.columns:
                        fig = px.pie(df, names='dominant_emotion', title='Emotion Distribution')
                        st.plotly_chart(fig, use_container_width=True)
            
            elif analytics_type == "Topic Modeling":
                st.markdown("### 🎯 Topic Modeling")
                
                n_topics = st.slider("Number of topics:", 3, 10, 5)
                
                if st.button("Extract Topics"):
                    with st.spinner("Extracting topics..."):
                        texts = df['clean_text'].tolist()
                        topics = analytics.extract_topics_lda(texts, n_words=10)
                        
                        for i, topic_words in enumerate(topics):
                            st.markdown(f"**Topic {i+1}:**")
                            st.write(", ".join(topic_words))
                            st.divider()
            
            elif analytics_type == "Keyword Analysis":
                st.markdown("### 🔑 Keyword Analysis")
                
                # Extract keywords per sentiment
                drivers = analytics.get_sentiment_drivers(df, top_n=15)
                
                cols = st.columns(len(drivers))
                
                for idx, (sentiment, keywords) in enumerate(drivers.items()):
                    with cols[idx]:
                        st.markdown(f"**{sentiment.upper()}**")
                        for word, count in keywords[:10]:
                            st.write(f"• {word} ({count})")
                
                # Hashtags
                if 'text' in df.columns:
                    st.divider()
                    st.markdown("### #️⃣ Top Hashtags")
                    
                    hashtags = analytics.extract_hashtags(df['text'].tolist())
                    
                    if hashtags:
                        hashtag_df = pd.DataFrame(hashtags[:20], columns=['Hashtag', 'Count'])
                        fig = px.bar(hashtag_df, x='Count', y='Hashtag', orientation='h',
                                    title='Top Hashtags')
                        st.plotly_chart(fig, use_container_width=True)
            
            elif analytics_type == "Emotion Analysis":
                st.markdown("### 😊 Emotion Analysis")
                
                if 'dominant_emotion' in df.columns:
                    emotion_stats = emotion_detector.get_emotion_stats(df)
                    
                    # Display stats
                    cols = st.columns(3)
                    emotions_list = list(emotion_stats.keys())
                    
                    for idx, (emotion, stats) in enumerate(emotion_stats.items()):
                        col_idx = idx % 3
                        with cols[col_idx]:
                            st.metric(
                                emotion.capitalize(),
                                f"{stats['count']} tweets",
                                f"Avg: {stats['mean']:.2f}"
                            )
            
            elif analytics_type == "Time Series":
                if 'date' in df.columns:
                    st.markdown("### 📅 Time Series Analysis")
                    
                    df_copy = df.copy()
                    df_copy['date'] = pd.to_datetime(df_copy['date'])
                    
                    # Daily sentiment
                    daily = df_copy.groupby([df_copy['date'].dt.date, 'sentiment']).size().reset_index(name='count')
                    
                    fig = px.line(daily, x='date', y='count', color='sentiment',
                                 title='Sentiment Over Time',
                                 color_discrete_map={'positive': '#2ecc71', 
                                                    'negative': '#e74c3c', 
                                                    'neutral': '#95a5a6'})
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("Date information not available")
        else:
            st.warning("⚠️ No analyzed data found. Please run the analysis first.")
            st.info("Run `python main.py` to generate analyzed data.")
    
    # ========== LOAD DATASET ==========
    elif page == "📁 Load Dataset":
        st.subheader("📁 Load and Analyze Dataset")
        
        uploaded_file = st.file_uploader("Upload your dataset (CSV)", type=['csv'])
        
        if uploaded_file:
            df = pd.read_csv(uploaded_file)
            
            st.write("Preview:", df.head())
            st.write(f"Shape: {df.shape[0]} rows × {df.shape[1]} columns")
            
            text_col = st.selectbox("Select text column:", df.columns)
            
            if st.button("🚀 Analyze Full Dataset", type="primary"):
                with st.spinner("Analyzing..."):
                    # Store in session state
                    st.session_state.dataset = df
                    st.session_state.text_column = text_col
                    
                    st.success("✅ Dataset loaded! Go to Batch Analysis to process.")
    
    # ========== EXPORT REPORTS ==========
    elif page == "📄 Export Reports":
        st.subheader("📄 Export Analysis Reports")
        
        results_path = 'data/processed/sentiment_results.csv'
        
        if os.path.exists(results_path):
            df = pd.read_csv(results_path)
            
            st.write(f"📊 Current dataset: {len(df)} tweets")
            
            report_type = st.radio("Select report type:", ["Excel Report", "Summary Report"])
            
            if report_type == "Excel Report":
                if st.button("📊 Generate Excel Report"):
                    with st.spinner("Generating Excel report..."):
                        filepath = report_gen.generate_excel_report(df, {})
                        
                        with open(filepath, 'rb') as f:
                            st.download_button(
                                "📥 Download Excel Report",
                                f,
                                file_name=os.path.basename(filepath),
                                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                            )
                        
                        st.success(f"✅ Report generated: {filepath}")
            
            else:  # Summary Report
                if st.button("📝 Generate Summary"):
                    summary = report_gen.generate_summary_report(
                        df,
                        model_name="Logistic Regression",
                        model_score=1.0
                    )
                    
                    st.text_area("Summary Report:", summary, height=400)
                    
                    st.download_button(
                        "📥 Download Summary",
                        summary,
                        "summary_report.txt",
                        "text/plain"
                    )
        else:
            st.warning("⚠️ No data available for export. Run analysis first.")
    
    # ========== ABOUT ==========
    elif page == "📚 About":
        st.subheader("📚 About This Project")
        
        st.markdown("""
        ## 🚀 Advanced Sentiment Analysis Platform
        
        This platform provides comprehensive sentiment analysis capabilities with:
        
        ### ✨ Key Features
        - **Real-time Sentiment Prediction** - Instant analysis of any text
        - **Emotion Detection** - Identify 6 core emotions (joy, sadness, anger, fear, surprise, neutral)
        - **Batch Processing** - Analyze multiple texts or entire datasets
        - **Advanced Analytics** - Topic modeling, clustering, keyword extraction
        - **Interactive Visualizations** - Charts, word clouds, time series
        - **Export Capabilities** - Generate Excel and summary reports
        
        ### 🛠️ Technologies Used
        - **Machine Learning**: Scikit-learn (Logistic Regression, SVM, Random Forest)
        - **NLP**: NLTK, SpaCy, TF-IDF Vectorization
        - **Visualization**: Matplotlib, Seaborn, Plotly, WordCloud
        - **Web Framework**: Streamlit
        - **Data Processing**: Pandas, NumPy
        
        ### 📊 Model Performance
        - **Algorithm**: Logistic Regression (best performer)
        - **Accuracy**: 100% on training data
        - **Classes**: 3 (Positive, Negative, Neutral)
        
        ### 👨‍💻 Author
        Data Science Student
        
        ### 📅 Version
        2.0 - Enhanced Edition (December 2025)
        
        ---
        
        **💡 Quick Start Guide:**
        1. Use **Live Predictor** for quick sentiment checks
        2. Upload datasets in **Batch Analysis** for bulk processing
        3. Explore insights in **Advanced Analytics**
        4. Export results using **Export Reports**
        
        **🔗 Resources:**
        - [Documentation](README.md)
        - [GitHub Repository](#)
        - [Report Issues](#)
        """)

if __name__ == "__main__":
    import numpy as np
    main()
