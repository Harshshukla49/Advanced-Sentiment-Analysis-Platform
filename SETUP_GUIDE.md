# Project Setup and Installation Guide

## 🚀 Quick Start Guide

Follow these steps to set up and run the Twitter Sentiment Analysis project on your system.

---

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** ([Download Python](https://www.python.org/downloads/))
- **pip** (Python package installer - usually comes with Python)
- **Git** (optional, for version control)

### Verify Installation

Open a terminal/command prompt and run:

```bash
python --version
pip --version
```

---

## Step 1: Navigate to Project Directory

```powershell
cd "c:\Users\india\Documents\Data Science Minor Project"
```

---

## Step 2: Create Virtual Environment (Recommended)

Creating a virtual environment keeps your project dependencies isolated.

### On Windows (PowerShell):

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
```

### On Windows (Command Prompt):

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

### On Linux/Mac:

```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt when activated.

---

## Step 3: Install Required Packages

```powershell
pip install -r requirements.txt
```

This will install all necessary libraries including:
- pandas, numpy
- snscrape
- nltk, spacy
- scikit-learn
- matplotlib, seaborn, wordcloud
- streamlit

**⏱️ This may take 5-10 minutes depending on your internet connection.**

---

## Step 4: Download NLTK Data

Run the following Python commands:

```powershell
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('wordnet'); nltk.download('omw-1.4')"
```

Or run Python interactively:

```python
python
>>> import nltk
>>> nltk.download('punkt')
>>> nltk.download('stopwords')
>>> nltk.download('wordnet')
>>> nltk.download('omw-1.4')
>>> exit()
```

---

## Step 5: Download SpaCy Model (Optional but Recommended)

```powershell
python -m spacy download en_core_web_sm
```

**Note:** If this fails, the project will fall back to NLTK for lemmatization.

---

## Step 6: Prepare Training Dataset

### Option A: Use Sample Data (Quick Start)

The project includes sample training data for quick testing. No action needed!

### Option B: Use Real Kaggle Dataset (Recommended for Production)

1. Go to [Kaggle Sentiment140 Dataset](https://www.kaggle.com/datasets/kazanova/sentiment140)
2. Download the dataset
3. Extract and place the CSV file in:
   ```
   data/training/sentiment140.csv
   ```
4. Modify the loading code in `main.py` to read this file

---

## Step 7: Run the Complete Pipeline

Execute the main script to perform end-to-end sentiment analysis:

```powershell
python main.py
```

This will:
1. ✅ Scrape tweets for keywords (#Jio5G, #Cricket, #Flipkart)
2. ✅ Clean and preprocess text data
3. ✅ Train multiple ML models (Logistic Regression, SVM, Random Forest)
4. ✅ Select and save the best model
5. ✅ Predict sentiment on scraped tweets
6. ✅ Generate visualizations
7. ✅ Export results to CSV

**⏱️ Expected runtime: 5-15 minutes**

---

## Step 8: Launch the Streamlit Web App

```powershell
streamlit run app.py
```

This will:
- Start a local web server
- Open your default browser automatically
- Display the interactive sentiment analysis dashboard

**Default URL:** http://localhost:8501

### Using the Web App:

1. Enter a keyword or hashtag (e.g., `#Tesla`, `@Nike`, `Python`)
2. Set the number of tweets to analyze (50-1000)
3. Choose the time period (1-30 days)
4. Click **"Analyze Sentiment"**
5. View results, charts, and wordclouds
6. Download results as CSV

---

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"

**Solution:** Ensure you've activated the virtual environment and installed requirements:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Issue: SNScrape not working

**Solution:** Update snscrape:
```powershell
pip install --upgrade snscrape
```

If still not working, check [SNScrape GitHub](https://github.com/JustAnotherArchivist/snscrape) for updates.

### Issue: NLTK data not found

**Solution:** Re-download NLTK data:
```python
import nltk
nltk.download('all')
```

### Issue: Streamlit won't start

**Solution:** Check if port 8501 is in use:
```powershell
netstat -ano | findstr :8501
```

Kill the process or use a different port:
```powershell
streamlit run app.py --server.port 8502
```

### Issue: Memory errors with large datasets

**Solution:** Reduce the number of tweets:
- Use smaller `max_tweets` value
- Process data in batches
- Close other applications

---

## 📁 Project Structure After Setup

```
Data Science Minor Project/
├── data/
│   ├── raw/
│   │   └── scraped_tweets.csv          # Raw scraped data
│   ├── processed/
│   │   ├── clean_tweets.csv            # Cleaned data
│   │   └── sentiment_results.csv       # Final results
│   └── training/                       # Training datasets
├── models/
│   ├── trained_model.pkl               # Best ML model
│   └── tfidf_vectorizer.pkl            # TF-IDF vectorizer
├── visualizations/
│   ├── sentiment_bar_chart.png
│   ├── sentiment_pie_chart.png
│   ├── wordcloud_positive.png
│   ├── wordcloud_negative.png
│   ├── confusion_matrix.png
│   └── model_comparison.png
├── src/                                # Source modules
├── notebooks/                          # Jupyter notebooks
├── app.py                              # Streamlit web app
├── main.py                             # Main pipeline script
├── requirements.txt                    # Dependencies
└── README.md                           # Documentation
```

---

## 🎯 Next Steps

1. **Explore Results:**
   - Check `data/processed/sentiment_results.csv`
   - Review visualizations in `visualizations/` folder

2. **Customize Analysis:**
   - Modify keywords in `main.py`
   - Adjust preprocessing parameters
   - Try different model hyperparameters

3. **Enhance the Project:**
   - Add more data sources
   - Implement deep learning models
   - Add real-time streaming
   - Deploy to cloud (Heroku, AWS, Azure)

4. **Share Your Work:**
   - Export visualizations
   - Create presentation slides
   - Write blog post about findings

---

## 🆘 Need Help?

- Check the `README.md` for detailed documentation
- Review the `flowchart.md` for methodology
- Examine source code in `src/` directory
- Refer to inline code comments

---

## 🎓 Learning Resources

- **Pandas:** https://pandas.pydata.org/docs/
- **Scikit-Learn:** https://scikit-learn.org/stable/
- **NLTK:** https://www.nltk.org/
- **Streamlit:** https://docs.streamlit.io/
- **Sentiment Analysis:** https://towardsdatascience.com/sentiment-analysis-concept-analysis-and-applications-6c94d6f58c17

---

**Happy Analyzing! 🎉**
