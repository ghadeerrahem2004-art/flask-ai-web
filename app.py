"""
Medical Decision Support System - Flask Web Application
=======================================================
AI-powered medical diagnosis web application using Flask.
Uses Random Forest model for disease prediction based on symptoms.

Author: AI Medical System
Date: 2024
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import os

# Import the ML model
from ml_model import get_model, get_all_symptoms, predict_disease, DISCLAIMER

# ============================================================================
# FLASK APP CONFIGURATION
# ============================================================================

app = Flask(__name__)
app.secret_key = 'medical-decision-support-system-secret-key-2024'

# Configuration
app.config['JSON_AS_ASCII'] = False  # Handle Arabic text properly
app.config['TEMPLATES_AUTO_RELOAD'] = True

# Initialize the model on startup
print("\n" + "="*70)
print("Medical Decision Support System - Web Application")
print("="*70)

# Load model
diagnoser = get_model()

# Get symptoms list for the frontend
ALL_SYMPTOMS = get_all_symptoms()

print(f"\nLoaded {len(ALL_SYMPTOMS)} symptoms for the interface.")
print("="*70 + "\n")


# ============================================================================
# ROUTES
# ============================================================================

@app.route('/')
def index():
    """
    Home page - Display symptom selection form.
    """
    # Organize symptoms into categories for better UX
    symptoms_by_category = _organize_symptoms_by_category(ALL_SYMPTOMS)
    
    return render_template(
        'index.html',
        symptoms=ALL_SYMPTOMS,
        symptoms_by_category=symptoms_by_category,
        disclaimer=DISCLAIMER
    )


@app.route('/predict', methods=['POST'])
def predict():
    """
    Handle form submission and return prediction results.
    """
    try:
        # Get form data
        patient_name = request.form.get('patient_name', '').strip()
        patient_age = request.form.get('patient_age', '').strip()
        
        # Get selected symptoms
        selected_symptoms = request.form.getlist('symptoms')
        
        # Validate input
        if not selected_symptoms:
            flash('Please select at least one symptom.', 'error')
            return redirect(url_for('index'))
        
        if not patient_name:
            flash('Please enter patient name.', 'error')
            return redirect(url_for('index'))
        
        # Make prediction
        predictions = predict_disease(selected_symptoms)
        
        # Filter to show only relevant predictions (probability > 0)
        relevant_predictions = [p for p in predictions if p['probability'] > 0]
        
        # Prepare data for display
        top_prediction = relevant_predictions[0] if relevant_predictions else None
        
        return render_template(
            'result.html',
            patient_name=patient_name,
            patient_age=patient_age,
            selected_symptoms=selected_symptoms,
            predictions=relevant_predictions,
            top_prediction=top_prediction,
            disclaimer=DISCLAIMER
        )
        
    except Exception as e:
        print(f"Error during prediction: {e}")
        flash(f'An error occurred during prediction: {str(e)}', 'error')
        return redirect(url_for('index'))


@app.route('/about')
def about():
    """About page with system information."""
    return render_template(
        'about.html',
        disclaimer=DISCLAIMER
    )


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def _organize_symptoms_by_category(symptoms):
    """
    Organize symptoms into categories for better UI presentation.
    
    Args:
        symptoms: List of all symptom strings
        
    Returns:
        Dictionary of category -> symptoms list
    """
    # Define symptom categories
    categories = {
        "أعراض عامة": ["حمى", "حمى خفيفة", "إرهاق", "تعب", "إرهاق", "ضعف", "تورم", 
                      "انتفاخ", "جفاف", "تعرق", "أرق", "شحب"],
        "ألم": ["ألم", "ألم أذن", "ألم أسفل البطن", "ألم بطني", "ألم حنجرة", 
               "ألم صدر", "ألم عضلي", "ألم مفصلي", "ألم موضعي", "ألم أثناء التبول"],
        "تنفس": ["سعال", "سعال جاف", "سعال شديد", "ضيق تنفس", "ضيق نفس", 
                "صعوبة تنفس خفيفة", "صفير", "سيلان أنف", "احتقان"],
        "هضمي": ["غثيان", "قيء", "قيء متكرر", "إسهال", "إسهال متكرر", 
                "تقلصات بطن", "تشنج أسفل البطن", "ألم بطني", "انتفاخ"],
        "بولي": ["تبول متكرر", "ألم أثناء التبول", "بول غائم", "حرقة أثناء التبول"],
        "عصبي": ["دوار", "صداع", "صداع أمامي", "صداع شديد", "صداع مفاجئ", 
                "صداع نصفي", "خدر في طرف", "ضعف", "ضعف تركيز", "ضعف عضلي"],
        "قلبي": ["خفقان", "خفقان قلب"],
        "بصري": ["رؤية ضبابية", "حساسية للضوء", "دموع العين", "التهاب عيون"],
        "جلدي": ["طفح جلدي", "طفح حويصلي", "حكة", "احمرار", "تقشر", 
                "جفاف الجلد", "يرقان"],
        "حساسية": ["حساسية", "حساسية للضوء", "حساسية لمسة", "عطس"]
    }
    
    organized = {}
    uncategorized = []
    
    for symptom in symptoms:
        found = False
        for category, cat_symptoms in categories.items():
            if any(s in symptom for s in cat_symptoms):
                if category not in organized:
                    organized[category] = []
                organized[category].append(symptom)
                found = True
                break
        
        if not found:
            uncategorized.append(symptom)
    
    # Add uncategorized symptoms
    if uncategorized:
        organized["أعراض أخرى"] = uncategorized
    
    return organized


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

if __name__ == '__main__':
    # Run the Flask application
    print("\n" + "="*70)
    print("Starting Medical Decision Support System Web Application...")
    print("="*70)
    print("\nOpen your browser and navigate to: http://127.0.0.1:5000")
    print("Press CTRL+C to stop the server.")
    print("="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
