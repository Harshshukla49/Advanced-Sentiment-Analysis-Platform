# Quick Reference Guide - Twitter Sentiment Analysis

## 🚀 Quick Commands

### Setup (One-time)
```powershell
# Install dependencies
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet')"

# Download SpaCy model (optional)
python -m spacy download en_core_web_sm
```

### Run Complete Pipeline
```powershell
python main.py
```

### Launch Web App
```powershell
streamlit run app.py
```

---

## 📚 Module Usage Examples

### 1. Data Collection

```python
from src.data_collector import TwitterDataCollector

# Initialize collector
collector = TwitterDataCollector(output_dir="data/raw")

# Scrape tweets
df = collector.scrape_tweets(
    keyword="#Python",
    max_tweets=500,
    lang="en"
)

# Save to CSV
collector.save_tweets(df, "python_tweets.csv")
```

### 2. Text Preprocessing

```python
from src.preprocessor import TextPreprocessor

# Initialize preprocessor
preprocessor = TextPreprocessor(use_spacy=True, remove_stopwords=True)

# Clean single text
clean_text = preprocessor.clean_text("Check out #Python! 🐍 https://python.org")

# Clean DataFrame
df_clean = preprocessor.clean_dataframe(
    df,
    text_column='text',
    output_column='clean_text'
)
```

### 3. Model Training

```python
from src.model_trainer import SentimentModelTrainer

# Initialize trainer
trainer = SentimentModelTrainer(model_dir="models")

# Prepare data
X_train, X_test, y_train, y_test = trainer.prepare_data(df, 'clean_text', 'sentiment')

# Vectorize
X_train_tfidf, X_test_tfidf = trainer.vectorize_data(X_train, X_test)

# Train all models
results = trainer.train_all_models(X_train_tfidf, X_test_tfidf, y_train, y_test)

# Select and save best model
best_name, best_model, best_score = trainer.select_best_model()
trainer.save_best_model()
```

### 4. Prediction

```python
# Load saved model
trainer = SentimentModelTrainer(model_dir="models")
trainer.best_model = trainer.load_model("trained_model.pkl")
trainer.vectorizer = trainer.load_vectorizer()

# Predict
texts = ["I love this!", "Terrible product"]
predictions = trainer.predict_sentiment(texts)
print(predictions)  # ['positive', 'negative']
```

### 5. Visualization

```python
from src.visualizer import SentimentVisualizer

# Initialize visualizer
visualizer = SentimentVisualizer(output_dir="visualizations")

# Create bar chart
visualizer.plot_sentiment_distribution_bar(df, save_path="bar_chart.png")

# Create pie chart
visualizer.plot_sentiment_pie_chart(df, save_path="pie_chart.png")

# Create word clouds
visualizer.create_sentiment_wordclouds(df, 'clean_text', 'sentiment')

# Create all visualizations
visualizer.create_all_visualizations(df, confusion_matrix=cm, model_comparison=comparison_df)
```

---

## 📁 Important File Locations

```
Project Root/
├── data/
│   ├── raw/scraped_tweets.csv              # Raw tweets
│   ├── processed/clean_tweets.csv          # Cleaned tweets
│   └── processed/sentiment_results.csv     # Final results
├── models/
│   ├── trained_model.pkl                   # Best model
│   └── tfidf_vectorizer.pkl                # Vectorizer
└── visualizations/                         # All charts
```

---

## 🎯 Common Tasks

### Analyze a New Topic
```python
from src.data_collector import TwitterDataCollector
from src.preprocessor import TextPreprocessor
from src.model_trainer import SentimentModelTrainer

# Collect
collector = TwitterDataCollector()
df = collector.scrape_tweets("#AI", max_tweets=1000)

# Clean
preprocessor = TextPreprocessor()
df_clean = preprocessor.clean_dataframe(df, 'text', 'clean_text')

# Predict
trainer = SentimentModelTrainer()
trainer.best_model = trainer.load_model("models/trained_model.pkl")
trainer.vectorizer = trainer.load_vectorizer()
predictions = trainer.predict_sentiment(df_clean['clean_text'].tolist())

# Save
df_clean['sentiment'] = predictions
df_clean.to_csv('ai_sentiment.csv', index=False)
```

### Compare Multiple Topics
```python
topics = ["#Python", "#Java", "#JavaScript"]
results = {}

for topic in topics:
    df = collector.scrape_tweets(topic, max_tweets=300)
    df_clean = preprocessor.clean_dataframe(df, 'text', 'clean_text')
    predictions = trainer.predict_sentiment(df_clean['clean_text'].tolist())
    
    results[topic] = {
        'positive': (predictions == 'positive').sum(),
        'negative': (predictions == 'negative').sum(),
        'neutral': (predictions == 'neutral').sum()
    }

print(pd.DataFrame(results).T)
```

---

## 🐛 Quick Troubleshooting

| Issue | Solution |
|-------|----------|
| Import errors | `pip install -r requirements.txt` |
| NLTK data missing | `python -c "import nltk; nltk.download('all')"` |
| SNScrape fails | `pip install --upgrade snscrape` |
| Model not found | Run `python main.py` first to train |
| Streamlit port busy | `streamlit run app.py --server.port 8502` |
| Memory error | Reduce `max_tweets` parameter |

---

## 📊 Model Performance Metrics

### Understanding Metrics

- **Accuracy**: Overall correctness
- **Precision**: Of positive predictions, how many are correct
- **Recall**: Of actual positives, how many were found
- **F1-Score**: Harmonic mean of precision and recall

### Typical Performance (trained on Sentiment140)

```
Logistic Regression: 85-87% accuracy
SVM: 87-89% accuracy (usually best)
Random Forest: 83-85% accuracy
```

---

## 🔧 Configuration Options

### Preprocessing Options
```python
preprocessor.clean_text(
    text,
    remove_urls=True,          # Remove links
    remove_mentions=True,      # Remove @mentions
    remove_hashtags=True,      # Remove # symbols
    remove_emojis=True,        # Remove emojis
    remove_special_chars=True, # Remove punctuation
    lowercase=True,            # Convert to lowercase
    remove_stopwords=True,     # Remove common words
    lemmatize=True             # Reduce to base form
)
```

### TF-IDF Parameters
```python
vectorizer = TfidfVectorizer(
    max_features=5000,         # Top 5000 words
    ngram_range=(1, 2),        # Unigrams + Bigrams
    min_df=2,                  # Min document frequency
    max_df=0.8                 # Max document frequency
)
```

### Model Hyperparameters
```python
# Logistic Regression
LogisticRegression(C=1.0, max_iter=1000)

# SVM
LinearSVC(C=1.0, max_iter=2000)

# Random Forest
RandomForestClassifier(n_estimators=100, max_depth=50)
```

---

## 💡 Tips & Best Practices

1. **Data Collection**
   - Start with smaller samples (100-500 tweets) for testing
   - Use specific keywords for better results
   - Check for sufficient recent tweets before scraping

2. **Preprocessing**
   - Always preview cleaned text before training
   - Keep original text column for reference
   - Remove very short tweets (< 3 words)

3. **Model Training**
   - Use balanced datasets when possible
   - Cross-validate for better estimates
   - Save intermediate results

4. **Visualization**
   - Use consistent color schemes
   - Add clear titles and labels
   - Save high-resolution images (dpi=300)

5. **Production Use**
   - Implement error handling
   - Add logging
   - Monitor performance over time
   - Retrain periodically with new data

---

## 📞 Support

- **Documentation**: See `README.md`
- **Setup Help**: See `SETUP_GUIDE.md`
- **Methodology**: See `flowchart.md`
- **Results**: See `CONCLUSION.md`

---

**Last Updated:** December 2025  
**Version:** 1.0
