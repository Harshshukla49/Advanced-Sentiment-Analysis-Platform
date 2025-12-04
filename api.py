"""
REST API for Sentiment Analysis
Flask-based API for sentiment predictions
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import sys

# Add src to path
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
sys.path.insert(0, parent_dir)

from src.preprocessor import TextPreprocessor
from src.emotion_detector import EmotionDetector

app = Flask(__name__)
CORS(app)

# Load models
MODEL_PATH = os.path.join(parent_dir, 'models', 'trained_model.pkl')
VECTORIZER_PATH = os.path.join(parent_dir, 'models', 'tfidf_vectorizer.pkl')

try:
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    preprocessor = TextPreprocessor(use_spacy=False, remove_stopwords=True)
    emotion_detector = EmotionDetector()
    print("✅ Models loaded successfully!")
except Exception as e:
    print(f"❌ Error loading models: {e}")
    model = None
    vectorizer = None


@app.route('/')
def home():
    """API home endpoint"""
    return jsonify({
        'message': 'Sentiment Analysis API',
        'version': '1.0',
        'endpoints': {
            '/predict': 'POST - Predict sentiment for text',
            '/predict_batch': 'POST - Predict sentiment for multiple texts',
            '/analyze': 'POST - Get detailed analysis with emotions',
            '/health': 'GET - Check API health'
        }
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'vectorizer_loaded': vectorizer is not None
    })


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict sentiment for a single text
    
    Request body:
    {
        "text": "Your text here"
    }
    """
    if model is None or vectorizer is None:
        return jsonify({'error': 'Models not loaded'}), 500
    
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({'error': 'Missing "text" field in request'}), 400
    
    text = data['text']
    
    # Preprocess
    clean_text = preprocessor.clean_text(text)
    
    # Vectorize
    text_vector = vectorizer.transform([clean_text])
    
    # Predict
    prediction = model.predict(text_vector)[0]
    probabilities = model.predict_proba(text_vector)[0]
    
    # Get class labels
    classes = model.classes_
    prob_dict = {cls: float(prob) for cls, prob in zip(classes, probabilities)}
    
    return jsonify({
        'text': text,
        'clean_text': clean_text,
        'sentiment': prediction,
        'confidence': float(max(probabilities)),
        'probabilities': prob_dict
    })


@app.route('/predict_batch', methods=['POST'])
def predict_batch():
    """
    Predict sentiment for multiple texts
    
    Request body:
    {
        "texts": ["Text 1", "Text 2", "Text 3"]
    }
    """
    if model is None or vectorizer is None:
        return jsonify({'error': 'Models not loaded'}), 500
    
    data = request.get_json()
    
    if not data or 'texts' not in data:
        return jsonify({'error': 'Missing "texts" field in request'}), 400
    
    texts = data['texts']
    
    if not isinstance(texts, list):
        return jsonify({'error': '"texts" must be a list'}), 400
    
    # Process all texts
    clean_texts = [preprocessor.clean_text(t) for t in texts]
    
    # Vectorize
    text_vectors = vectorizer.transform(clean_texts)
    
    # Predict
    predictions = model.predict(text_vectors)
    probabilities = model.predict_proba(text_vectors)
    
    # Format results
    results = []
    for i, (text, pred, probs) in enumerate(zip(texts, predictions, probabilities)):
        classes = model.classes_
        prob_dict = {cls: float(prob) for cls, prob in zip(classes, probs)}
        
        results.append({
            'index': i,
            'text': text,
            'sentiment': pred,
            'confidence': float(max(probs)),
            'probabilities': prob_dict
        })
    
    return jsonify({
        'count': len(results),
        'results': results
    })


@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Get detailed analysis including sentiment and emotions
    
    Request body:
    {
        "text": "Your text here"
    }
    """
    if model is None or vectorizer is None:
        return jsonify({'error': 'Models not loaded'}), 500
    
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({'error': 'Missing "text" field in request'}), 400
    
    text = data['text']
    
    # Preprocess
    clean_text = preprocessor.clean_text(text)
    
    # Sentiment prediction
    text_vector = vectorizer.transform([clean_text])
    prediction = model.predict(text_vector)[0]
    probabilities = model.predict_proba(text_vector)[0]
    
    classes = model.classes_
    prob_dict = {cls: float(prob) for cls, prob in zip(classes, probabilities)}
    
    # Emotion detection
    emotions = emotion_detector.detect_emotions(text)
    dominant_emotion, emotion_confidence = emotion_detector.get_dominant_emotion(text)
    
    # Text statistics
    words = clean_text.split()
    
    return jsonify({
        'text': text,
        'clean_text': clean_text,
        'statistics': {
            'length': len(text),
            'word_count': len(words),
            'character_count': len(text.replace(' ', ''))
        },
        'sentiment': {
            'label': prediction,
            'confidence': float(max(probabilities)),
            'probabilities': prob_dict
        },
        'emotions': {
            'scores': emotions,
            'dominant': dominant_emotion,
            'confidence': emotion_confidence
        }
    })


if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 Starting Sentiment Analysis API")
    print("="*60)
    print("\n📡 API will be available at: http://localhost:5000")
    print("\n📚 Available endpoints:")
    print("  - GET  /         - API information")
    print("  - GET  /health   - Health check")
    print("  - POST /predict  - Single text prediction")
    print("  - POST /predict_batch - Batch predictions")
    print("  - POST /analyze  - Detailed analysis")
    print("\n" + "="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
