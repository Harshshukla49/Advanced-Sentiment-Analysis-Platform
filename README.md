# Sentiment Analysis of Twitter Data - Data Science Minor Project

## 📌 Project Overview

This project performs **sentiment analysis** on Twitter data to classify public opinion about trending topics or brands. The system scrapes recent tweets, processes text data, trains machine learning models, and provides real-time sentiment predictions through an interactive web interface.

## 🎯 Objective

Analyze public sentiment about trending topics or brands on Twitter (e.g., #Jio5G, #Cricket, #Flipkart) and classify tweets into:
- **Positive** 😊
- **Negative** 😞
- **Neutral** 😐

## 📊 Abstract

Social media platforms like Twitter have become a rich source of public opinion data. This project leverages Natural Language Processing (NLP) and Machine Learning techniques to extract, process, and analyze sentiment from Twitter data. By training multiple classification models on labeled datasets and comparing their performance, we identify the most effective approach for sentiment prediction. The system provides actionable insights through comprehensive visualizations and an interactive web application.

## ❓ Problem Statement

With millions of tweets posted daily, manually analyzing public sentiment about products, services, or events is impractical. Organizations need automated systems to:
- Monitor brand reputation in real-time
- Understand customer feedback
- Track public opinion on trending topics
- Make data-driven decisions based on sentiment trends

This project addresses these challenges by building an end-to-end sentiment analysis pipeline that can process and classify tweets automatically.

## 🛠️ Tech Stack

- **Python 3.8+**
- **Data Collection**: SNScrape (no API keys required)
- **Data Processing**: Pandas, NumPy
- **NLP**: NLTK, SpaCy
- **Machine Learning**: Scikit-Learn
- **Visualization**: Matplotlib, Seaborn, WordCloud
- **Deployment**: Streamlit
- **Development**: Jupyter Notebook

## 📁 Project Structure

```
Data Science Minor Project/
├── data/
│   ├── raw/                    # Raw scraped tweets
│   ├── processed/              # Cleaned and processed data
│   └── training/               # Kaggle training dataset
├── models/
│   ├── trained_model.pkl       # Best performing model
│   └── tfidf_vectorizer.pkl    # TF-IDF vectorizer
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_visualization.ipynb
├── src/
│   ├── data_collector.py       # Tweet scraping module
│   ├── preprocessor.py         # Text cleaning module
│   ├── model_trainer.py        # Model training module
│   └── visualizer.py           # Visualization module
├── visualizations/             # Generated charts and wordclouds
├── app.py                      # Streamlit web application
├── requirements.txt            # Project dependencies
├── flowchart.md               # Methodology flowchart
└── README.md                  # This file
```

## 🔄 Methodology

### 1. Data Collection
- Scrape recent tweets using **SNScrape** library
- No API keys or authentication required
- Collect tweets based on keywords, hashtags, or mentions
- Extract tweet text, date, likes, retweets, and user information

### 2. Data Preprocessing
- **Text Cleaning**:
  - Remove URLs and mentions
  - Remove special characters and emojis
  - Convert text to lowercase
  - Remove extra whitespaces
- **NLP Processing**:
  - Tokenization
  - Remove stopwords (NLTK)
  - Lemmatization using SpaCy
- **Feature Extraction**:
  - TF-IDF Vectorization

### 3. Model Training
- Load labeled dataset from Kaggle
- Split data into training and testing sets (80-20)
- Train multiple models:
  - Logistic Regression
  - Support Vector Machine (SVM)
  - Random Forest Classifier
- Evaluate using:
  - Accuracy Score
  - F1-Score
  - Precision & Recall
  - Confusion Matrix
- Select best performing model

### 4. Sentiment Prediction
- Apply trained model to scraped tweets
- Classify as Positive, Negative, or Neutral
- Export results to CSV

### 5. Visualization
- Sentiment distribution bar chart
- Pie chart showing sentiment percentages
- WordCloud for positive tweets
- WordCloud for negative tweets
- Time-series sentiment trends

### 6. Deployment (Optional)
- Interactive Streamlit web application
- Real-time sentiment analysis
- Dynamic visualizations
- CSV export functionality

## 🚀 Getting Started

### Prerequisites
```bash
Python 3.8 or higher
pip (Python package manager)
```

### Installation

1. **Clone or navigate to project directory**
```bash
cd "c:\Users\india\Documents\Data Science Minor Project"
```

2. **Install required packages**
```bash
pip install -r requirements.txt
```

3. **Download NLTK data**
```python
python -c "import nltk; nltk.download('stopwords'); nltk.download('punkt'); nltk.download('wordnet')"
```

4. **Download SpaCy model**
```bash
python -m spacy download en_core_web_sm
```

### Usage

#### Option 1: Jupyter Notebooks (Step-by-step)
```bash
jupyter notebook
```
Then run notebooks in sequence:
1. `01_data_collection.ipynb`
2. `02_data_preprocessing.ipynb`
3. `03_model_training.ipynb`
4. `04_visualization.ipynb`

#### Option 2: Streamlit Web App (End-to-end)
```bash
streamlit run app.py
```

## 📈 Expected Results

### Model Performance (Example)
| Model | Accuracy | F1-Score | Precision | Recall |
|-------|----------|----------|-----------|--------|
| Logistic Regression | 85.2% | 0.84 | 0.86 | 0.82 |
| SVM | 87.5% | 0.87 | 0.88 | 0.86 |
| Random Forest | 83.1% | 0.82 | 0.84 | 0.80 |

### Visualizations
- Sentiment distribution charts
- WordClouds highlighting frequent terms
- Confusion matrices for model evaluation
- Time-based sentiment trends

## 📝 Deliverables

✅ Well-commented source code (.py and .ipynb)  
✅ Abstract and problem statement  
✅ Methodology with flowchart  
✅ Output visualizations and screenshots  
✅ Trained models (saved as .pkl files)  
✅ Results exported to CSV  
✅ Streamlit web application  
✅ Comprehensive documentation  

## 🎓 Learning Outcomes

- Practical experience with web scraping
- Text preprocessing and NLP techniques
- Machine learning model comparison
- Model evaluation and selection
- Data visualization best practices
- Web application deployment

## 🔮 Future Enhancements

- Real-time streaming analysis
- Multi-language support
- Deep learning models (LSTM, BERT)
- Sentiment intensity scoring
- Topic modeling integration
- Database integration for historical analysis

## 👥 Contributors

**Your Name** - Data Science Student

## 📄 License

This project is for educational purposes as part of a Data Science Minor Project.

## 🙏 Acknowledgments

- Kaggle for providing labeled datasets
- SNScrape developers for the scraping tool
- NLTK and SpaCy teams for NLP libraries
- Streamlit for the deployment framework

---

**Note**: This project is designed for educational purposes. Please respect Twitter's terms of service and data privacy regulations when scraping and analyzing social media data.
