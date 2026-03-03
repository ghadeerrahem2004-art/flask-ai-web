"""
Medical Decision Support System - ML Model Module
=================================================
This module handles the AI-powered diagnosis logic using Machine Learning.
It uses a Random Forest Classifier to predict diseases based on symptoms.

Author: AI Medical System
Date: 2024
"""

import os
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# ============================================================================
# IMPORTANT DISCLAIMER
# ============================================================================
DISCLAIMER = "This system is a decision support tool and does not replace professional medical diagnosis. Always consult with a qualified healthcare professional."


class MedicalDiagnoser:
    """
    AI-powered Medical Diagnoser using Random Forest Classifier
    -----------------------------------------------------------
    This class handles all ML-based diagnosis operations:
    - Loading and preprocessing training data
    - Making predictions with probability estimates
    """
    
    def __init__(self, model_dir=None):
        """
        Initialize the medical diagnoser.
        
        Args:
            model_dir: Directory containing model files (defaults to this file's directory)
        """
        if model_dir is None:
            model_dir = os.path.dirname(os.path.abspath(__file__))
        
        self.model_dir = model_dir
        self.model = None
        self.feature_columns = []
        self.disease_classes = []
        self.diseases_info = []
        
        # Load model on initialization
        self._load_model()
    
    def _load_model(self):
        """Load the trained Random Forest model."""
        print("\n" + "="*50)
        print("Loading AI Diagnosis Model...")
        print("="*50)
        
        try:
            # Load CSV data
            csv_path = os.path.join(self.model_dir, "symptoms_disease.csv")
            df = pd.read_csv(csv_path)
            
            # Get feature columns (all columns except 'Disease')
            self.feature_columns = [col for col in df.columns if col != 'Disease']
            X = df[self.feature_columns]
            y = df['Disease']
            
            # Get disease classes
            self.disease_classes = sorted(y.unique().tolist())
            
            print(f"Dataset loaded: {len(df)} disease patterns")
            print(f"Features (symptoms): {len(self.feature_columns)}")
            print(f"Diseases: {len(self.disease_classes)}")
            
            # Train the model
            self._train_model(X, y)
            
            # Load disease info
            self._load_disease_info()
            
            print("\nModel loaded successfully!")
            
        except FileNotFoundError as e:
            print(f"Error: {e}")
            print("Please ensure symptoms_disease.csv exists in the project directory.")
            self.model = None
        except Exception as e:
            print(f"Error loading model: {e}")
            self.model = None
    
    def _train_model(self, X, y):
        """Train the Random Forest classifier."""
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=None,
            min_samples_split=2,
            min_samples_leaf=1,
            bootstrap=False,
            random_state=42,
            n_jobs=-1
        )
        
        self.model.fit(X, y)
        print("Random Forest model trained successfully!")
    
    def _load_disease_info(self):
        """Load disease information from data.json."""
        try:
            json_path = os.path.join(self.model_dir, "data.json")
            with open(json_path, 'r', encoding='utf-8') as f:
                self.diseases_info = json.load(f)
        except FileNotFoundError:
            print("Warning: data.json not found.")
            self.diseases_info = []
    
    def get_all_symptoms(self):
        """Return list of all available symptoms."""
        return self.feature_columns
    
    def get_all_diseases(self):
        """Return list of all diseases."""
        return self.disease_classes
    
    def predict(self, user_symptoms):
        """
        Predict disease based on user symptoms.
        
        Args:
            user_symptoms: List of symptom strings from user input
            
        Returns:
            List of prediction results with disease, probability, and recommendation
        """
        if self.model is None:
            return [{
                "disease": "Error",
                "probability": 0,
                "recommendation": "Model not loaded. Please restart the application.",
                "matched_symptoms": [],
                "total_symptoms": 0
            }]
        
        if not user_symptoms:
            return [{
                "disease": "No symptoms provided",
                "probability": 0,
                "recommendation": "Please select at least one symptom.",
                "matched_symptoms": [],
                "total_symptoms": 0
            }]
        
        # Convert symptoms to feature vector
        feature_vector = self._symptoms_to_vector(user_symptoms)
        
        try:
            # Make prediction
            prediction = self.model.predict([feature_vector])[0]
            probabilities = self.model.predict_proba([feature_vector])[0]
            
            # Build results list
            results = []
            
            # Create list of (disease, probability) tuples
            disease_probs = []
            for i, disease in enumerate(self.model.classes_):
                disease_probs.append({
                    "disease": disease,
                    "probability": probabilities[i] * 100
                })
            
            # Sort by probability (descending)
            disease_probs.sort(key=lambda x: x["probability"], reverse=True)
            
            # Get matched symptoms for each disease
            user_set = set([s.lower() for s in user_symptoms])
            
            for dp in disease_probs:
                if dp["probability"] > 0:
                    # Find matched symptoms
                    disease_info = self._get_disease_info(dp["disease"])
                    matched_symptoms = []
                    total_symptoms = 0
                    
                    if disease_info:
                        disease_symptoms = set([s.lower() for s in disease_info.get('symptoms', [])])
                        matched_symptoms = list(user_set & disease_symptoms)
                        total_symptoms = len(disease_info.get('symptoms', []))
                    
                    results.append({
                        "disease": dp["disease"],
                        "probability": round(dp["probability"], 1),
                        "recommendation": self._get_recommendation(dp["probability"]),
                        "matched_symptoms": matched_symptoms,
                        "total_symptoms": total_symptoms
                    })
            
            return results
            
        except Exception as e:
            print(f"Error during prediction: {e}")
            return [{
                "disease": "Error",
                "probability": 0,
                "recommendation": f"Prediction error: {str(e)}",
                "matched_symptoms": [],
                "total_symptoms": 0
            }]
    
    def _symptoms_to_vector(self, symptoms):
        """
        Convert user symptom list to feature vector.
        
        Args:
            symptoms: List of symptom strings
            
        Returns:
            Binary feature vector (list of 0s and 1s)
        """
        user_symptoms_lower = [s.lower().strip() for s in symptoms]
        
        feature_vector = []
        for symptom in self.feature_columns:
            symptom_lower = symptom.lower()
            # Check if symptom matches any user symptom
            found = any(symptom_lower in us or us in symptom_lower 
                      for us in user_symptoms_lower)
            feature_vector.append(1 if found else 0)
        
        return feature_vector
    
    def _get_recommendation(self, probability):
        """Get medical recommendation based on probability percentage."""
        if probability < 20:
            return "راقب الحالة - احتمال منخفض 🟢"
        elif probability < 40:
            return "استشر طبيباً للتأكد 🟡"
        elif probability < 60:
            return "ينصح بزيارة الطبيب 🟠"
        elif probability < 80:
            return "استشر طبيباً في أقرب وقت 🔴"
        else:
            return "حالة تستدعي اهتماماً فورياً! 🚨"
    
    def _get_disease_info(self, disease_name):
        """Get disease information from data.json."""
        for disease in self.diseases_info:
            if disease.get('name') == disease_name:
                return disease
        return None


# ============================================================================
# Global model instance (loaded once)
# ============================================================================
_model_instance = None


def get_model():
    """Get or create the global model instance."""
    global _model_instance
    if _model_instance is None:
        _model_instance = MedicalDiagnoser()
    return _model_instance


def predict_disease(symptoms):
    """Convenience function to predict disease from symptoms."""
    model = get_model()
    return model.predict(symptoms)


def get_all_symptoms():
    """Get all available symptoms."""
    model = get_model()
    return model.get_all_symptoms()


def get_all_diseases():
    """Get all supported diseases."""
    model = get_model()
    return model.get_all_diseases()
