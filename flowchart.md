# Project Methodology Flowchart

## Complete Sentiment Analysis Pipeline

```
┌─────────────────────────────────────────────────────────────────┐
│                     START PROJECT                                │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│              PHASE 1: DATA COLLECTION                            │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  • Define target keywords/hashtags                        │  │
│  │    (#Jio5G, #Cricket, #Flipkart, etc.)                    │  │
│  │                                                            │  │
│  │  • Configure SNScrape parameters                          │  │
│  │    - Tweet count limit                                    │  │
│  │    - Date range                                           │  │
│  │    - Language filter (English)                            │  │
│  │                                                            │  │
│  │  • Scrape tweets using SNScrape                           │  │
│  │    - No API keys required                                 │  │
│  │    - Extract: text, date, likes, retweets                 │  │
│  │                                                            │  │
│  │  • Save raw data to CSV                                   │  │
│  │    → data/raw/scraped_tweets.csv                          │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│            PHASE 2: DATA PREPROCESSING                           │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  TEXT CLEANING PIPELINE:                                  │  │
│  │                                                            │  │
│  │  1. Remove URLs and links                                 │  │
│  │     Pattern: http(s)?://\S+                               │  │
│  │                                                            │  │
│  │  2. Remove mentions (@username)                           │  │
│  │     Pattern: @\w+                                         │  │
│  │                                                            │  │
│  │  3. Remove hashtag symbols (keep text)                    │  │
│  │     #Jio5G → Jio5G                                        │  │
│  │                                                            │  │
│  │  4. Remove emojis and special characters                  │  │
│  │     Keep only alphanumeric + spaces                       │  │
│  │                                                            │  │
│  │  5. Convert to lowercase                                  │  │
│  │     "GREAT Product!" → "great product"                    │  │
│  │                                                            │  │
│  │  6. Remove extra whitespaces                              │  │
│  │     "too   many  spaces" → "too many spaces"              │  │
│  │                                                            │  │
│  │  7. Tokenization                                          │  │
│  │     "great product" → ["great", "product"]                │  │
│  │                                                            │  │
│  │  8. Remove stopwords (NLTK)                               │  │
│  │     Remove: the, is, at, which, on, etc.                  │  │
│  │                                                            │  │
│  │  9. Lemmatization (SpaCy)                                 │  │
│  │     "running" → "run", "better" → "good"                  │  │
│  │                                                            │  │
│  │  10. Save processed data                                  │  │
│  │      → data/processed/clean_tweets.csv                    │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│              PHASE 3: MODEL TRAINING                             │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  1. Load Kaggle labeled dataset                           │  │
│  │     (Sentiment140 or similar)                             │  │
│  │     Format: [text, sentiment]                             │  │
│  │                                                            │  │
│  │  2. Apply same preprocessing pipeline                     │  │
│  │                                                            │  │
│  │  3. Feature Extraction - TF-IDF                           │  │
│  │     • max_features = 5000                                 │  │
│  │     • ngram_range = (1, 2)                                │  │
│  │     • Convert text to numerical vectors                   │  │
│  │                                                            │  │
│  │  4. Train-Test Split (80-20)                              │  │
│  │                                                            │  │
│  │  5. Train Multiple Models:                                │  │
│  │     ┌──────────────────────────────────────┐              │  │
│  │     │ A. Logistic Regression               │              │  │
│  │     │    • C = 1.0                         │              │  │
│  │     │    • max_iter = 1000                 │              │  │
│  │     │    • solver = 'lbfgs'                │              │  │
│  │     └──────────────────────────────────────┘              │  │
│  │     ┌──────────────────────────────────────┐              │  │
│  │     │ B. Support Vector Machine (SVM)      │              │  │
│  │     │    • kernel = 'linear'               │              │  │
│  │     │    • C = 1.0                         │              │  │
│  │     └──────────────────────────────────────┘              │  │
│  │     ┌──────────────────────────────────────┐              │  │
│  │     │ C. Random Forest                     │              │  │
│  │     │    • n_estimators = 100              │              │  │
│  │     │    • max_depth = 50                  │              │  │
│  │     └──────────────────────────────────────┘              │  │
│  │                                                            │  │
│  │  6. Model Evaluation:                                     │  │
│  │     • Accuracy Score                                      │  │
│  │     • Precision, Recall, F1-Score                         │  │
│  │     • Confusion Matrix                                    │  │
│  │     • Classification Report                               │  │
│  │                                                            │  │
│  │  7. Select Best Model (highest F1-score)                  │  │
│  │                                                            │  │
│  │  8. Save trained model & vectorizer                       │  │
│  │     → models/trained_model.pkl                            │  │
│  │     → models/tfidf_vectorizer.pkl                         │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│           PHASE 4: SENTIMENT PREDICTION                          │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  1. Load saved model and vectorizer                       │  │
│  │                                                            │  │
│  │  2. Load preprocessed scraped tweets                      │  │
│  │                                                            │  │
│  │  3. Transform tweets using TF-IDF vectorizer              │  │
│  │                                                            │  │
│  │  4. Predict sentiment for each tweet                      │  │
│  │     Output: Positive / Negative / Neutral                 │  │
│  │                                                            │  │
│  │  5. Add predictions to dataframe                          │  │
│  │                                                            │  │
│  │  6. Calculate sentiment statistics:                       │  │
│  │     • % Positive                                          │  │
│  │     • % Negative                                          │  │
│  │     • % Neutral                                           │  │
│  │     • Total tweet count                                   │  │
│  │                                                            │  │
│  │  7. Export results to CSV                                 │  │
│  │     → data/processed/sentiment_results.csv                │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│              PHASE 5: VISUALIZATION                              │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  1. Sentiment Distribution Bar Chart                      │  │
│  │     • X-axis: Sentiment categories                        │  │
│  │     • Y-axis: Tweet count                                 │  │
│  │     • Colors: Green, Red, Gray                            │  │
│  │                                                            │  │
│  │  2. Sentiment Pie Chart                                   │  │
│  │     • Show percentage distribution                        │  │
│  │     • Display counts in labels                            │  │
│  │                                                            │  │
│  │  3. WordCloud - Positive Tweets                           │  │
│  │     • Extract positive tweets only                        │  │
│  │     • Generate word frequency visualization               │  │
│  │     • Color scheme: Green/Blue                            │  │
│  │                                                            │  │
│  │  4. WordCloud - Negative Tweets                           │  │
│  │     • Extract negative tweets only                        │  │
│  │     • Generate word frequency visualization               │  │
│  │     • Color scheme: Red/Orange                            │  │
│  │                                                            │  │
│  │  5. Confusion Matrix Heatmap                              │  │
│  │     • Show model prediction accuracy                      │  │
│  │                                                            │  │
│  │  6. Model Comparison Chart                                │  │
│  │     • Bar chart: Accuracy, F1-score per model             │  │
│  │                                                            │  │
│  │  7. Save all visualizations                               │  │
│  │     → visualizations/*.png                                │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│         PHASE 6: WEB APP DEPLOYMENT (Optional)                   │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  Streamlit Application Features:                          │  │
│  │                                                            │  │
│  │  1. User Input Section                                    │  │
│  │     • Text input for keyword/hashtag                      │  │
│  │     • Number slider for tweet count                       │  │
│  │     • Date range picker                                   │  │
│  │                                                            │  │
│  │  2. Real-time Data Collection                             │  │
│  │     • Scrape tweets based on input                        │  │
│  │     • Show progress bar                                   │  │
│  │                                                            │  │
│  │  3. Automated Processing                                  │  │
│  │     • Clean and preprocess tweets                         │  │
│  │     • Apply trained model                                 │  │
│  │     • Generate predictions                                │  │
│  │                                                            │  │
│  │  4. Interactive Dashboard                                 │  │
│  │     • Display sentiment statistics                        │  │
│  │     • Show visualizations                                 │  │
│  │     • Display sample tweets by sentiment                  │  │
│  │                                                            │  │
│  │  5. Export Functionality                                  │  │
│  │     • Download results as CSV                             │  │
│  │     • Download visualizations                             │  │
│  │                                                            │  │
│  │  6. Run with: streamlit run app.py                        │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────┬───────────────────────────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────────────────────────┐
│                    PROJECT COMPLETE                              │
│                                                                  │
│  ✓ Tweets collected and processed                               │
│  ✓ Models trained and evaluated                                 │
│  ✓ Sentiment predictions generated                              │
│  ✓ Visualizations created                                       │
│  ✓ Results exported to CSV                                      │
│  ✓ Web app deployed (optional)                                  │
│  ✓ Documentation complete                                       │
└─────────────────────────────────────────────────────────────────┘
```

## Key Decision Points

### Model Selection Criteria
```
IF Accuracy(SVM) > Accuracy(LR) AND Accuracy(SVM) > Accuracy(RF)
    THEN Select SVM
ELSE IF Accuracy(LR) > Accuracy(RF)
    THEN Select Logistic Regression
ELSE
    THEN Select Random Forest
```

### Data Quality Checks
```
FOR each tweet:
    IF length(cleaned_text) < 3 words
        THEN Remove tweet
    IF contains non-English characters
        THEN Remove tweet
    IF is duplicate
        THEN Remove tweet
```

## Performance Optimization

1. **Data Collection**: Limit to 1000-5000 tweets for faster processing
2. **Feature Extraction**: Use max_features=5000 to balance accuracy and speed
3. **Model Training**: Use cross-validation only for final model
4. **Caching**: Save intermediate results to avoid reprocessing

## Error Handling

- Network errors during scraping → Retry mechanism
- Missing data → Fill with empty string or remove row
- Model loading errors → Retrain if necessary
- Invalid inputs in web app → Display user-friendly error messages
