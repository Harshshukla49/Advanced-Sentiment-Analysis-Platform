# ⚡ QUICK START GUIDE - Enhanced Sentiment Analysis

## 🚀 30-Second Setup

```bash
# 1. Activate virtual environment
venv\Scripts\activate

# 2. Train models (first time only)
python main.py

# 3. Launch enhanced app
streamlit run app_enhanced.py
```

**Done!** App runs at `http://localhost:8501`

---

## 📱 What Can You Do?

### Option 1: **Live Predictor** 🔮
```
1. Click "Live Predictor" in sidebar
2. Type any text
3. Click "Analyze"
4. See sentiment + emotions instantly
```

### Option 2: **Batch Analysis** 📊
```
1. Click "Batch Analysis"
2. Paste multiple texts OR upload CSV
3. Click "Analyze"
4. Download results
```

### Option 3: **Advanced Analytics** 📈
```
1. Click "Advanced Analytics"
2. Explore: Topics, Keywords, Emotions, Trends
3. View interactive charts
```

### Option 4: **Export Reports** 📄
```
1. Click "Export Reports"
2. Choose: Excel or Summary
3. Click "Generate"
4. Download report
```

---

## 🎯 Quick Examples

### Example 1: Analyze Single Text
```
Input: "I absolutely love this product!"
Output:
  ✅ Sentiment: POSITIVE (95% confidence)
  😊 Emotion: JOY
  📊 Probabilities: Positive 95%, Neutral 3%, Negative 2%
```

### Example 2: Batch Analysis
```
Input (3 texts):
  - "Great service!"
  - "Terrible experience"
  - "It's okay"

Output (CSV):
  Text               | Sentiment | Emotion  | Confidence
  ------------------ | --------- | -------- | ----------
  Great service!     | positive  | joy      | 92%
  Terrible experience| negative  | anger    | 88%
  It's okay          | neutral   | neutral  | 75%
```

---

## 🔧 Alternative: Use REST API

### Start API
```bash
python api.py
```

### Test It
```bash
# Windows PowerShell
Invoke-WebRequest -Uri http://localhost:5000/predict -Method POST -ContentType "application/json" -Body '{"text":"I love this!"}'

# Command Line (with curl)
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d "{\"text\":\"I love this!\"}"
```

---

## 📊 All Available Features

| Feature | Location | What It Does |
|---------|----------|--------------|
| **Live Prediction** | Live Predictor | Instant sentiment + emotion |
| **Batch Processing** | Batch Analysis | Analyze 100s of texts |
| **Topic Modeling** | Advanced Analytics | Find hidden themes |
| **Keyword Extraction** | Advanced Analytics | Top words per sentiment |
| **Emotion Analysis** | Advanced Analytics | Detailed emotion stats |
| **Time Series** | Advanced Analytics | Temporal patterns |
| **Excel Reports** | Export Reports | Multi-sheet workbook |
| **Summary Reports** | Export Reports | Text summary |
| **Word Clouds** | Auto-generated | Visual word frequency |
| **Interactive Charts** | All pages | Plotly visualizations |

---

## 🎨 Cool Visualizations You'll See

1. **Sentiment Pie Chart** - Distribution of positive/negative/neutral
2. **Emotion Wheel** - 6 emotions visualized
3. **Word Clouds** - Different colors per sentiment
4. **Time Series** - Sentiment trends over time
5. **Heatmaps** - Activity by day/hour
6. **Bar Charts** - Top keywords, hashtags
7. **Gauge Meter** - Overall sentiment score

---

## 💡 Pro Tips

### Tip 1: Use Batch for Large Datasets
```
✅ DO: Upload CSV with 1000 tweets
❌ DON'T: Use Live Predictor 1000 times
```

### Tip 2: Export After Analysis
```
Always click "Download Results" to save your work
```

### Tip 3: Check Advanced Analytics
```
Topic Modeling reveals insights you might miss
```

### Tip 4: Use API for Integration
```
Integrate with other apps via REST API
```

---

## 🐛 Quick Troubleshooting

### Problem: "Model Not Found"
```bash
✅ Solution: python main.py
```

### Problem: Port 8501 in use
```bash
✅ Solution: streamlit run app_enhanced.py --server.port 8502
```

### Problem: API not working
```bash
✅ Solution: Make sure python api.py is running
```

### Problem: Import errors
```bash
✅ Solution: pip install -r requirements.txt
```

---

## 📦 File Outputs

After running, you'll have:

```
📁 Project/
  ├── models/
  │   ├── trained_model.pkl          ← ML model
  │   └── tfidf_vectorizer.pkl       ← Vectorizer
  │
  ├── visualizations/
  │   ├── sentiment_distribution.png  ← Charts
  │   ├── wordcloud_positive.png      ← Word clouds
  │   └── ...more charts
  │
  ├── reports/
  │   ├── sentiment_report.xlsx       ← Excel report
  │   └── summary_report.txt          ← Text summary
  │
  ├── data/
  │   ├── processed/
  │   │   └── sentiment_results.csv   ← Analysis results
  │   └── sentiment_analysis.db       ← Database
```

---

## 🎯 Common Use Cases

### Use Case 1: **Social Media Manager**
```
1. Upload customer tweets CSV
2. View sentiment distribution
3. Check emotion analysis
4. Export Excel report for team
5. Identify negative feedback for response
```

### Use Case 2: **Product Reviewer**
```
1. Paste product reviews
2. Analyze sentiment trends
3. Extract keyword insights
4. Generate summary report
```

### Use Case 3: **Data Scientist**
```
1. Load large dataset
2. Run topic modeling
3. Analyze clustering
4. Export for further analysis
```

### Use Case 4: **Developer**
```
1. Start API
2. Integrate with your app
3. Get real-time predictions
4. Store in database
```

---

## 🚀 Advanced Usage

### Run Complete Demo
```bash
python demo_features.py
```
Shows all features in action!

### Access Database
```python
from src.database import SentimentDatabase

db = SentimentDatabase()
runs = db.get_analysis_runs()
print(runs)
```

### Generate Custom Report
```python
from src.report_generator import ReportGenerator
import pandas as pd

df = pd.read_csv('data/processed/sentiment_results.csv')
report_gen = ReportGenerator()
report_gen.generate_excel_report(df, {}, 'my_report.xlsx')
```

---

## 📱 Mobile-Friendly

The Streamlit app works on mobile browsers!
```
Access: http://YOUR_IP:8501
```

---

## 🎓 For Presentations

### Show This Flow:
1. **Live Demo** - Type text, get instant results
2. **Batch Upload** - Upload CSV, show results table
3. **Analytics** - Show topic modeling + charts
4. **Export** - Generate & download Excel report
5. **API** - Show curl command + JSON response

**Time needed**: 5-10 minutes  
**Wow factor**: ⭐⭐⭐⭐⭐

---

## 📞 Quick Reference

| Command | What It Does |
|---------|-------------|
| `python main.py` | Train models |
| `streamlit run app_enhanced.py` | Launch web app |
| `python api.py` | Start REST API |
| `python demo_features.py` | Run feature demo |

---

## ✨ That's It!

You're ready to use your **advanced sentiment analysis platform**!

**Questions?** Check `README_ENHANCED.md` for detailed docs.

**Issues?** See troubleshooting section above.

**Happy Analyzing!** 🚀📊🎉

---

*Version 2.0 | December 2025 | Quick Start Guide*
