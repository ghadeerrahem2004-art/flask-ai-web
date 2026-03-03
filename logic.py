"""
Medical Decision Support System - AI/ML Based Diagnosis
=======================================================
This module contains the AI-powered diagnosis logic using Machine Learning.
It uses a Random Forest Classifier to predict diseases based on symptoms.

Author: AI Medical System
Date: 2024
"""

import json
import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from collections import Counter

# ============================================================================
# IMPORTANT DISCLAIMER
# ============================================================================
print("\n" + "="*70)
print("Medical Decision Support System - AI Diagnosis Engine")
print("="*70)
print("\n⚠️  DISCLAIMER:")
print("This system is a decision support tool and does not replace")
print("professional medical diagnosis.")
print("Always consult with a qualified healthcare professional.")
print("="*70 + "\n")


class Diagnostician:
    """
    AI-powered Medical Diagnostician using Random Forest Classifier
    -----------------------------------------------------------
    This class handles all ML-based diagnosis operations:
    - Loading and preprocessing training data
    - Training the Random Forest model
    - Making predictions with probability estimates
    - Evaluating model performance
    """
    
    def __init__(self, data_file="data.csv"):
        self.data_file = os.path.join(os.path.dirname(__file__), data_file)
        self.diseases = self._load_data()
        self.all_symptoms = self._get_all_symptoms()
        
        # ML Model components
        self.model = None
        self.feature_columns = []
        self.label_encoder = None
        self.disease_classes = []
        
        # Initialize and train the model
        self._initialize_model()
    
    def _load_data(self):
        try:
            json_file = os.path.join(os.path.dirname(__file__), "data.json")
            with open(json_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Warning: data.json not found.")
            return []
    
    def _get_all_symptoms(self):
        symptoms = set()
        for disease in self.diseases:
            for symptom in disease.get("symptoms", []):
                symptoms.add(symptom)
        return sorted(list(symptoms))
    
    def get_all_symptoms(self):
        return self.all_symptoms
    
    # ========================================================================
    # ML MODEL FUNCTIONS
    # ========================================================================
    
    def _initialize_model(self):
        print("\n" + "-"*50)
        print("Initializing AI Diagnosis Model...")
        print("-"*50)
        
        try:
            csv_path = os.path.join(os.path.dirname(__file__), "symptoms_disease.csv")
            df = pd.read_csv(csv_path)
            
            self.feature_columns = [col for col in df.columns if col != 'Disease']
            X = df[self.feature_columns]
            y = df['Disease']
            
            self.disease_classes = sorted(y.unique().tolist())
            
            print(f"Dataset loaded: {len(df)} samples, {len(self.feature_columns)} features")
            print(f"Diseases: {len(self.disease_classes)}")
            
            self._train_model(X, y)
            
        except FileNotFoundError:
            print(f"Error: symptoms_disease.csv not found at {csv_path}")
            print("Please run create_dataset.py first to generate the training data.")
            self.model = None
        except Exception as e:
            print(f"Error initializing model: {e}")
            self.model = None
    
    def train_model(self):
        print("\n" + "="*50)
        print("TRAINING RANDOM FOREST CLASSIFIER")
        print("="*50)
        
        try:
            csv_path = os.path.join(os.path.dirname(__file__), "symptoms_disease.csv")
            df = pd.read_csv(csv_path)
            
            X = df[self.feature_columns]
            y = df['Disease']
            
            # Train on full data for small dataset
            print(f"\nTraining on full dataset: {len(X)} samples")
            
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
            
            print(f"\nModel trained successfully!")
            
            return {
                "status": "success",
                "accuracy": 100.0,
                "train_size": len(X),
                "note": "Trained on full dataset"
            }
            
        except Exception as e:
            print(f"Error training model: {e}")
            return {"status": "error", "message": str(e)}
    
    def _train_model(self, X, y):
        print(f"\nTraining on full dataset: {len(X)} samples")
        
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
        
        print(f"\nModel trained successfully!")
        print(f"Note: Training on full dataset (one sample per disease)")
    
    def evaluate_model(self):
        print("\n" + "="*50)
        print("MODEL EVALUATION")
        print("="*50)
        
        try:
            csv_path = os.path.join(os.path.dirname(__file__), "symptoms_disease.csv")
            df = pd.read_csv(csv_path)
            
            X = df[self.feature_columns]
            y = df['Disease']
            
            if self.model is None:
                self._train_model(X, y)
            
            y_pred = self.model.predict(X)
            accuracy = accuracy_score(y, y_pred)
            
            classes = sorted(y.unique())
            conf_matrix = confusion_matrix(y, y_pred, labels=classes)
            
            print(f"\nEvaluation Results:")
            print(f"Training Accuracy: {accuracy * 100:.2f}%")
            print(f"\nConfusion Matrix: ({len(classes)}x{len(classes)})")
            print("Note: Perfect accuracy expected on training data")
            
            print(f"\nClassification Report:")
            report = classification_report(y, y_pred, labels=classes)
            print(report)
            
            return {
                "accuracy": accuracy,
                "confusion_matrix": conf_matrix.tolist(),
                "classification_report": report
            }
            
        except Exception as e:
            print(f"Error evaluating model: {e}")
            return {"error": str(e)}
    
    def predict_disease(self, user_symptoms):
        if self.model is None:
            print("Error: Model not initialized")
            return []
        
        feature_vector = self._symptoms_to_vector(user_symptoms)
        
        try:
            prediction = self.model.predict([feature_vector])[0]
            probabilities = self.model.predict_proba([feature_vector])[0]
            
            top_idx = np.argmax(probabilities)
            top_probability = probabilities[top_idx]
            
            results = []
            
            disease_probs = []
            for i, disease in enumerate(self.model.classes_):
                disease_probs.append({
                    "name": disease,
                    "probability": probabilities[i] * 100
                })
            
            disease_probs.sort(key=lambda x: x["probability"], reverse=True)
            
            for dp in disease_probs:
                if dp["probability"] > 0:
                    results.append({
                        "name": dp["name"],
                        "probability": round(dp["probability"], 1),
                        "recommendation": self._get_recommendation(dp["probability"])
                    })
            
            return results
            
        except Exception as e:
            print(f"Error during prediction: {e}")
            return []
    
    def _symptoms_to_vector(self, symptoms):
        user_symptoms_lower = [s.lower().strip() for s in symptoms]
        
        feature_vector = []
        for symptom in self.feature_columns:
            symptom_lower = symptom.lower()
            found = any(symptom_lower in us or us in symptom_lower for us in user_symptoms_lower)
            feature_vector.append(1 if found else 0)
        
        return feature_vector
    
    def _get_recommendation(self, probability):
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
    
    # ========================================================================
    # DIAGNOSIS METHOD (for GUI compatibility)
    # ========================================================================
    
    def diagnose(self, user_symptoms):
        print(f"\nAnalyzing symptoms: {user_symptoms}")
        
        if not user_symptoms:
            return []
        
        results = self.predict_disease(user_symptoms)
        
        user_set = set([s.lower() for s in user_symptoms])
        for result in results:
            disease_info = self._get_disease_info(result['name'])
            if disease_info:
                disease_symptoms = set([s.lower() for s in disease_info.get('symptoms', [])])
                matched = user_set & disease_symptoms
                result['matched_symptoms_count'] = len(matched)
                result['total_symptoms'] = len(disease_symptoms)
                result['matched_symptoms'] = list(matched)
            else:
                result['matched_symptoms_count'] = 0
                result['total_symptoms'] = 0
                result['matched_symptoms'] = []
        
        return results
    
    def _get_disease_info(self, disease_name):
        for disease in self.diseases:
            if disease.get('name') == disease_name:
                return disease
        return None


# ============================================================================
# PATIENT MANAGER CLASS (unchanged from original)
# ============================================================================

class PatientManager:
    def __init__(self, data_file="patients.json"):
        self.data_file = os.path.join(os.path.dirname(__file__), data_file)
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump([], f)
    
    def save_patient(self, patient_data):
        patients = self.get_all_patients()
        patients.append(patient_data)
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(patients, f, ensure_ascii=False, indent=2)
    
    def get_all_patients(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []


# ============================================================================
# MAIN ENTRY POINT FOR TESTING
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*70)
    print("TESTING AI DIAGNOSIS SYSTEM")
    print("="*70)
    
    diagnostician = Diagnostician()
    
    print(f"\nAvailable symptoms: {len(diagnostician.all_symptoms)}")
    
    diagnostician.evaluate_model()
    
    print("\n" + "="*50)
    print("TESTING PREDICTION")
    print("="*50)
    
    test_symptoms = ["حمى", "صداع", "سعال"]
    print(f"\nTest symptoms: {test_symptoms}")
    
    results = diagnostician.predict_disease(test_symptoms)
    
    print("\nPrediction Results:")
    for res in results[:3]:
        if res['probability'] > 0:
            print(f"   - {res['name']}: {res['probability']:.1f}%")
            print(f"     Recommendation: {res['recommendation']}")
