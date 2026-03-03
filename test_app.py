"""
Test script for Flask Medical Decision Support System
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test that all required modules can be imported"""
    print("="*50)
    print("TEST 1: Import Testing")
    print("="*50)
    
    try:
        from flask import Flask
        print("✅ Flask imported successfully")
        
        from ml_model import get_model, get_all_symptoms, predict_disease, DISCLAIMER
        print("✅ ML model modules imported successfully")
        print(f"✅ Disclaimer loaded: {DISCLAIMER[:50]}...")
        
        return True
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def test_model_loading():
    """Test that the model loads correctly"""
    print("\n" + "="*50)
    print("TEST 2: Model Loading")
    print("="*50)
    
    try:
        from ml_model import get_model, get_all_symptoms
        
        model = get_model()
        symptoms = get_all_symptoms()
        
        print(f"✅ Model loaded successfully")
        print(f"✅ Number of symptoms: {len(symptoms)}")
        
        return True, symptoms
    except Exception as e:
        print(f"❌ Model loading error: {e}")
        return False, []

def test_prediction():
    """Test prediction functionality"""
    print("\n" + "="*50)
    print("TEST 3: Prediction Testing")
    print("="*50)
    
    try:
        from ml_model import predict_disease
        
        # Test with sample symptoms
        test_symptoms = ["حمى", "صداع", "سعال"]
        print(f"Testing with symptoms: {test_symptoms}")
        
        results = predict_disease(test_symptoms)
        
        if results:
            print(f"✅ Prediction successful!")
            print(f"   Number of results: {len(results)}")
            if results[0].get('disease'):
                print(f"   Top prediction: {results[0]['disease']}")
                print(f"   Probability: {results[0].get('probability', 0)}%")
            return True
        else:
            print("❌ No prediction results")
            return False
            
    except Exception as e:
        print(f"❌ Prediction error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_flask_app():
    """Test Flask app routes"""
    print("\n" + "="*50)
    print("TEST 4: Flask App Testing")
    print("="*50)
    
    try:
        from app import app
        
        # Test client
        client = app.test_client()
        
        # Test home page
        response = client.get('/')
        if response.status_code == 200:
            print("✅ Home page (/) loads successfully")
        else:
            print(f"❌ Home page failed with status: {response.status_code}")
            return False
        
        # Test about page
        response = client.get('/about')
        if response.status_code == 200:
            print("✅ About page (/about) loads successfully")
        else:
            print(f"❌ About page failed with status: {response.status_code}")
        
        # Test prediction (GET - should redirect)
        response = client.get('/predict')
        if response.status_code in [200, 302, 405]:
            print("✅ Prediction endpoint (/predict) responds correctly")
        else:
            print(f"❌ Prediction endpoint failed with status: {response.status_code}")
        
        return True
        
    except Exception as e:
        print(f"❌ Flask app error: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_templates():
    """Test that templates exist and are valid"""
    print("\n" + "="*50)
    print("TEST 5: Template Files")
    print("="*50)
    
    template_files = [
        'templates/index.html',
        'templates/result.html', 
        'templates/about.html'
    ]
    
    all_exist = True
    for template in template_files:
        if os.path.exists(template):
            print(f"✅ {template} exists")
        else:
            print(f"❌ {template} missing")
            all_exist = False
    
    return all_exist

def test_static_files():
    """Test static files"""
    print("\n" + "="*50)
    print("TEST 6: Static Files")
    print("="*50)
    
    static_files = [
        'static/style.css'
    ]
    
    all_exist = True
    for static_file in static_files:
        if os.path.exists(static_file):
            size = os.path.getsize(static_file)
            print(f"✅ {static_file} exists ({size} bytes)")
        else:
            print(f"❌ {static_file} missing")
            all_exist = False
    
    return all_exist

if __name__ == "__main__":
    print("\n" + "="*70)
    print("🧪 Medical Decision Support System - Test Suite")
    print("="*70 + "\n")
    
    # Run tests
    results = {}
    
    # Test 1: Imports
    results['imports'] = test_imports()
    
    # Test 2: Model loading
    model_result, symptoms = test_model_loading()
    results['model'] = model_result
    
    # Test 3: Prediction
    results['prediction'] = test_prediction()
    
    # Test 4: Templates
    results['templates'] = test_templates()
    
    # Test 5: Static files
    results['static'] = test_static_files()
    
    # Test 6: Flask app (only if model loaded)
    if results['model']:
        results['flask'] = test_flask_app()
    else:
        print("\n⚠️ Skipping Flask app test - model not loaded")
        results['flask'] = False
    
    # Summary
    print("\n" + "="*70)
    print("📊 TEST SUMMARY")
    print("="*70)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name.upper()}: {status}")
    
    print(f"\n   Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! The application is ready for deployment.")
    else:
        print("\n⚠️ Some tests failed. Please review the errors above.")
    
    print("="*70)
