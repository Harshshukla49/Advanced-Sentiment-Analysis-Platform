# Kaggle Training Dataset

## 📥 Download Instructions

To train the sentiment analysis models with real-world data, please download a labeled sentiment dataset from Kaggle.

### Recommended Dataset: Sentiment140

**Dataset Link:** https://www.kaggle.com/datasets/kazanova/sentiment140

**Description:**
- Contains 1.6 million tweets
- Each tweet labeled as positive or negative
- Extracted using Twitter API
- Great for training sentiment classifiers

### Download Steps:

1. Visit the Kaggle dataset page (link above)
2. Click "Download" button (requires Kaggle account)
3. Extract the downloaded ZIP file
4. Rename the CSV file to `sentiment140.csv`
5. Place it in this directory: `data/training/sentiment140.csv`

### Alternative Datasets:

You can also use these datasets from Kaggle:

1. **Twitter Airline Sentiment**
   - URL: https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment
   - Size: ~15,000 tweets
   - 3 classes: positive, negative, neutral

2. **Twitter US Airline Sentiment**
   - URL: https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment
   - Size: 14,640 tweets
   - Good for testing

3. **IMDB Movie Reviews** (Alternative)
   - URL: https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews
   - Size: 50,000 reviews
   - Binary: positive/negative

### Data Format

The CSV file should have at least these columns:
- **text**: The tweet/review text
- **sentiment**: The sentiment label (positive, negative, neutral)

Example:
```csv
text,sentiment
"I love this product! It's amazing.",positive
"Terrible service. Very disappointed.",negative
"It's okay. Nothing special.",neutral
```

### Using Custom Dataset

If you have your own labeled dataset:

1. Ensure it's in CSV format
2. Required columns: `text` and `sentiment`
3. Place in `data/training/` directory
4. Modify `main.py` to load your file:

```python
# In main.py, modify the data loading section:
df_train = pd.read_csv('data/training/your_dataset.csv')
```

---

## ⚠️ Note

The project includes sample training data for quick testing. However, for production-quality models, please use a real dataset from Kaggle or your own labeled data.

---

## 📊 Data Statistics (Sentiment140)

- **Total Tweets:** 1,600,000
- **Positive:** 800,000 (50%)
- **Negative:** 800,000 (50%)
- **Date Range:** 2009
- **Language:** English
- **File Size:** ~238 MB (compressed)

---

## 🔐 Privacy & Ethics

When working with Twitter data:
- Respect user privacy
- Do not share personally identifiable information
- Use data for educational/research purposes
- Follow Twitter's Terms of Service
- Be mindful of bias in the data

---

**Need Help?** Check the `SETUP_GUIDE.md` for detailed installation instructions.
