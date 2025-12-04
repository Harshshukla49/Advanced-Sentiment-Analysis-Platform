"""
Model Training Module - Twitter Sentiment Analysis
Trains and evaluates multiple classification models
"""

import pandas as pd
import numpy as np
import pickle
import os
from typing import Dict, Tuple, List, Optional
import logging

# Scikit-learn imports
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    classification_report, confusion_matrix
)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class SentimentModelTrainer:
    """
    A class to train and evaluate sentiment analysis models
    """
    
    def __init__(self, model_dir: str = "models"):
        """
        Initialize the model trainer
        
        Args:
            model_dir: Directory to save trained models
        """
        self.model_dir = model_dir
        os.makedirs(model_dir, exist_ok=True)
        
        self.vectorizer = None
        self.models = {}
        self.results = {}
        self.best_model = None
        self.best_model_name = None
    
    def create_vectorizer(
        self,
        max_features: int = 5000,
        ngram_range: Tuple[int, int] = (1, 2),
        min_df: int = 2,
        max_df: float = 0.8
    ) -> TfidfVectorizer:
        """
        Create TF-IDF vectorizer
        
        Args:
            max_features: Maximum number of features
            ngram_range: N-gram range (unigrams and bigrams)
            min_df: Minimum document frequency
            max_df: Maximum document frequency
        
        Returns:
            Configured TF-IDF vectorizer
        """
        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            min_df=min_df,
            max_df=max_df,
            lowercase=True,
            strip_accents='unicode',
            stop_words='english'
        )
        
        logger.info(f"TF-IDF Vectorizer created with max_features={max_features}")
        return self.vectorizer
    
    def prepare_data(
        self,
        df: pd.DataFrame,
        text_column: str = 'clean_text',
        label_column: str = 'sentiment',
        test_size: float = 0.2,
        random_state: int = 42
    ) -> Tuple:
        """
        Prepare data for training
        
        Args:
            df: DataFrame with text and labels
            text_column: Column name containing cleaned text
            label_column: Column name containing sentiment labels
            test_size: Proportion of test set
            random_state: Random seed for reproducibility
        
        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        logger.info("Preparing data for training...")
        
        # Remove rows with missing values
        df = df.dropna(subset=[text_column, label_column])
        
        X = df[text_column].values
        y = df[label_column].values
        
        logger.info(f"Total samples: {len(X)}")
        logger.info(f"Label distribution:\n{pd.Series(y).value_counts()}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y,
            test_size=test_size,
            random_state=random_state,
            stratify=y
        )
        
        logger.info(f"Training samples: {len(X_train)}")
        logger.info(f"Testing samples: {len(X_test)}")
        
        return X_train, X_test, y_train, y_test
    
    def vectorize_data(self, X_train: np.ndarray, X_test: np.ndarray) -> Tuple:
        """
        Transform text data using TF-IDF vectorizer
        
        Args:
            X_train: Training text data
            X_test: Testing text data
        
        Returns:
            Tuple of (X_train_tfidf, X_test_tfidf)
        """
        logger.info("Vectorizing text data...")
        
        if self.vectorizer is None:
            self.create_vectorizer()
        
        # Fit and transform training data
        X_train_tfidf = self.vectorizer.fit_transform(X_train)
        
        # Transform test data
        X_test_tfidf = self.vectorizer.transform(X_test)
        
        logger.info(f"TF-IDF matrix shape: {X_train_tfidf.shape}")
        
        return X_train_tfidf, X_test_tfidf
    
    def train_logistic_regression(
        self,
        X_train,
        y_train,
        C: float = 1.0,
        max_iter: int = 1000
    ):
        """Train Logistic Regression model"""
        logger.info("Training Logistic Regression...")
        
        model = LogisticRegression(
            C=C,
            max_iter=max_iter,
            solver='lbfgs',
            random_state=42,
            n_jobs=-1
        )
        
        model.fit(X_train, y_train)
        self.models['Logistic Regression'] = model
        
        logger.info("Logistic Regression trained successfully")
        return model
    
    def train_svm(self, X_train, y_train, C: float = 1.0):
        """Train Support Vector Machine model"""
        logger.info("Training SVM...")
        
        model = LinearSVC(
            C=C,
            max_iter=2000,
            random_state=42,
            dual=False
        )
        
        model.fit(X_train, y_train)
        self.models['SVM'] = model
        
        logger.info("SVM trained successfully")
        return model
    
    def train_random_forest(
        self,
        X_train,
        y_train,
        n_estimators: int = 100,
        max_depth: int = 50
    ):
        """Train Random Forest model"""
        logger.info("Training Random Forest...")
        
        model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42,
            n_jobs=-1
        )
        
        model.fit(X_train, y_train)
        self.models['Random Forest'] = model
        
        logger.info("Random Forest trained successfully")
        return model
    
    def evaluate_model(
        self,
        model,
        X_test,
        y_test,
        model_name: str
    ) -> Dict:
        """
        Evaluate a trained model
        
        Args:
            model: Trained model
            X_test: Test features
            y_test: Test labels
            model_name: Name of the model
        
        Returns:
            Dictionary with evaluation metrics
        """
        logger.info(f"Evaluating {model_name}...")
        
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted', zero_division=0)
        recall = recall_score(y_test, y_pred, average='weighted', zero_division=0)
        f1 = f1_score(y_test, y_pred, average='weighted', zero_division=0)
        
        # Get classification report
        report = classification_report(y_test, y_pred, zero_division=0)
        
        # Get confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        
        results = {
            'model_name': model_name,
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'classification_report': report,
            'confusion_matrix': cm,
            'predictions': y_pred
        }
        
        self.results[model_name] = results
        
        logger.info(f"{model_name} - Accuracy: {accuracy:.4f}, F1-Score: {f1:.4f}")
        
        return results
    
    def train_all_models(self, X_train, X_test, y_train, y_test) -> Dict:
        """
        Train and evaluate all models
        
        Returns:
            Dictionary with all model results
        """
        logger.info("="*60)
        logger.info("Starting training for all models...")
        logger.info("="*60)
        
        # Train Logistic Regression
        lr_model = self.train_logistic_regression(X_train, y_train)
        self.evaluate_model(lr_model, X_test, y_test, 'Logistic Regression')
        
        # Train SVM
        svm_model = self.train_svm(X_train, y_train)
        self.evaluate_model(svm_model, X_test, y_test, 'SVM')
        
        # Train Random Forest
        rf_model = self.train_random_forest(X_train, y_train)
        self.evaluate_model(rf_model, X_test, y_test, 'Random Forest')
        
        logger.info("="*60)
        logger.info("All models trained and evaluated")
        logger.info("="*60)
        
        return self.results
    
    def select_best_model(self, metric: str = 'f1_score') -> Tuple:
        """
        Select the best performing model
        
        Args:
            metric: Metric to use for selection (accuracy, f1_score, etc.)
        
        Returns:
            Tuple of (best_model_name, best_model, best_score)
        """
        if not self.results:
            raise ValueError("No models have been trained yet")
        
        best_score = -1
        best_name = None
        
        for name, results in self.results.items():
            score = results[metric]
            if score > best_score:
                best_score = score
                best_name = name
        
        self.best_model_name = best_name
        self.best_model = self.models[best_name]
        
        logger.info(f"Best model: {best_name} with {metric} = {best_score:.4f}")
        
        return best_name, self.best_model, best_score
    
    def save_model(self, model, filename: str):
        """Save a trained model to disk"""
        filepath = os.path.join(self.model_dir, filename)
        with open(filepath, 'wb') as f:
            pickle.dump(model, f)
        logger.info(f"Model saved to: {filepath}")
    
    def save_vectorizer(self, filename: str = "tfidf_vectorizer.pkl"):
        """Save the TF-IDF vectorizer"""
        if self.vectorizer is None:
            raise ValueError("Vectorizer has not been created yet")
        
        filepath = os.path.join(self.model_dir, filename)
        with open(filepath, 'wb') as f:
            pickle.dump(self.vectorizer, f)
        logger.info(f"Vectorizer saved to: {filepath}")
    
    def save_best_model(self):
        """Save the best performing model and vectorizer"""
        if self.best_model is None:
            self.select_best_model()
        
        self.save_model(self.best_model, "trained_model.pkl")
        self.save_vectorizer()
    
    def load_model(self, filename: str):
        """Load a trained model from disk"""
        filepath = os.path.join(self.model_dir, filename)
        with open(filepath, 'rb') as f:
            model = pickle.load(f)
        logger.info(f"Model loaded from: {filepath}")
        return model
    
    def load_vectorizer(self, filename: str = "tfidf_vectorizer.pkl"):
        """Load the TF-IDF vectorizer"""
        filepath = os.path.join(self.model_dir, filename)
        with open(filepath, 'rb') as f:
            self.vectorizer = pickle.load(f)
        logger.info(f"Vectorizer loaded from: {filepath}")
        return self.vectorizer
    
    def predict_sentiment(self, texts: List[str]) -> np.ndarray:
        """
        Predict sentiment for new texts
        
        Args:
            texts: List of text strings
        
        Returns:
            Array of predictions
        """
        if self.best_model is None:
            raise ValueError("No model loaded. Train a model or load from disk first.")
        
        if self.vectorizer is None:
            raise ValueError("No vectorizer loaded. Train or load vectorizer first.")
        
        # Transform texts
        X_tfidf = self.vectorizer.transform(texts)
        
        # Predict
        predictions = self.best_model.predict(X_tfidf)
        
        return predictions
    
    def get_model_comparison(self) -> pd.DataFrame:
        """
        Get a comparison of all trained models
        
        Returns:
            DataFrame with model comparison
        """
        if not self.results:
            raise ValueError("No models have been trained yet")
        
        comparison = []
        for name, results in self.results.items():
            comparison.append({
                'Model': name,
                'Accuracy': results['accuracy'],
                'Precision': results['precision'],
                'Recall': results['recall'],
                'F1-Score': results['f1_score']
            })
        
        df = pd.DataFrame(comparison)
        df = df.sort_values('F1-Score', ascending=False)
        
        return df


# Example usage
if __name__ == "__main__":
    # Example: Load a sample dataset (you would use your actual dataset)
    # This is just for demonstration
    
    # Create sample data
    sample_data = {
        'clean_text': [
            'love product great quality',
            'terrible experience bad service',
            'okay nothing special',
            'amazing fast delivery',
            'worst purchase ever',
            'good value money',
        ] * 100,  # Repeat for more data
        'sentiment': [
            'positive', 'negative', 'neutral',
            'positive', 'negative', 'positive'
        ] * 100
    }
    
    df = pd.DataFrame(sample_data)
    
    # Initialize trainer
    trainer = SentimentModelTrainer()
    
    # Prepare data
    X_train, X_test, y_train, y_test = trainer.prepare_data(df)
    
    # Vectorize data
    X_train_tfidf, X_test_tfidf = trainer.vectorize_data(X_train, X_test)
    
    # Train all models
    results = trainer.train_all_models(X_train_tfidf, X_test_tfidf, y_train, y_test)
    
    # Get model comparison
    comparison = trainer.get_model_comparison()
    print("\n=== Model Comparison ===")
    print(comparison)
    
    # Select and save best model
    best_name, best_model, best_score = trainer.select_best_model()
    trainer.save_best_model()
    
    # Test prediction
    test_texts = ['this is amazing', 'terrible product']
    predictions = trainer.predict_sentiment(test_texts)
    print(f"\nPredictions: {predictions}")
