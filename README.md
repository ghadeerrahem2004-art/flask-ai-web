# Medical Decision Support System 🤖🏥

## Overview

This is an AI-powered Medical Decision Support System that uses a Random Forest Classifier to predict diseases based on patient symptoms. The application is built with Flask and provides a bilingual (Arabic/English) interface.

### ⚠️ Important Disclaimer

> **This system is a decision support tool and does not replace professional medical diagnosis. Always consult with a qualified healthcare professional.**

---

## 🚀 Features

- **AI-Powered Diagnosis**: Uses Random Forest Machine Learning algorithm
- **Bilingual Interface**: Arabic and English support
- **Symptom Selection**: Easy checkbox-based symptom input
- **Probability Estimates**: Shows prediction confidence percentages
- **Medical Recommendations**: Provides appropriate medical advice based on probability
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Professional UI**: Clean, academic, medical-themed design

---

## 📁 Project Structure

```
medical-decision-support/
├── app.py                  # Main Flask application
├── ml_model.py            # ML model loading and prediction
├── logic.py               # Diagnosis logic
├── data.json              # Disease information database
├── symptoms_disease.csv  # Training data for ML model
├── requirements.txt       # Python dependencies
├── runtime.txt           # Python version specification
├── Procfile              # Deployment configuration
├── README.md             # This file
├── templates/            # HTML templates
│   ├── index.html        # Home page with symptom selection
│   ├── result.html       # Prediction results page
│   └── about.html        # About the system page
└── static/               # Static files
    └── style.css         # Professional medical styling
```

---

## 🛠️ Local Development Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project**

2. **Create a virtual environment** (recommended)
   
```
bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # Linux/Mac
   python3 -m venv venv
   source venv/bin/activate
   
```

3. **Install dependencies**
   
```
bash
   pip install -r requirements.txt
   
```

4. **Run the application**
   
```
bash
   python app.py
   
```

5. **Open in browser**
   Navigate to: `http://127.0.0.1:5000`

---

## 🌐 Deployment

### Option 1: Render.com (Recommended - Free)

1. **Prepare your project**
   - Ensure all files are committed to a Git repository
   - Create a `requirements.txt` (already included)
   - Create a `Procfile` (already included)
   - Create a `runtime.txt` (already included)

2. **Deploy to Render**
   - Go to [Render.com](https://render.com) and sign up
   - Create a new "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python app.py`
     - **Python Version**: 3.11.5 (or as specified in runtime.txt)

3. **Environment Variables**
   - Set `FLASK_ENV` = `production` (optional)
   - Keep `DEBUG` = `False` for production

4. **Deploy**
   - Click "Create Web Service"
   - Wait for deployment to complete
   - Your app will be available at a URL like: `https://your-app-name.onrender.com`

### Option 2: PythonAnywhere (Free)

1. **Sign up** at [PythonAnywhere.com](https://www.pythonanywhere.com/)

2. **Upload files**
   - Use the "Files" tab to upload your project files
   - Or clone from GitHub

3. **Set up virtual environment**
   
```
bash
   mkvirtualenv venv
   pip install -r requirements.txt
   
```

4. **Configure Web App**
   - Go to "Web" tab
   - Add a new web app
   - Select "Flask" and your Python version
   - Edit the WSGI configuration file to point to your app.py

5. **Reload** the web app

### Option 3: Railway

1. **Install Railway CLI**
   
```
bash
   npm install -g @railway/cli
   
```

2. **Login and initialize**
   
```
bash
   railway login
   railway init
   
```

3. **Deploy**
   
```
bash
   railway up
   
```

### Option 4: Heroku

1. **Install Heroku CLI**

2. **Deploy**
   
```
bash
   heroku create your-app-name
   git push heroku main
   heroku open
   
```

---

## 🔧 Configuration

### Changing the Port

In `app.py`, modify the last line:
```
python
app.run(debug=True, host='0.0.0.0', port=5000)
```

### Adding More Diseases

1. Add disease info to `data.json`
2. Update `symptoms_disease.csv` with new disease patterns
3. Restart the application

---

## 📊 How It Works

1. **User Input**: Patient selects symptoms from the checklist
2. **Data Processing**: Symptoms are converted to feature vector
3. **ML Prediction**: Random Forest model predicts disease probabilities
4. **Results Display**: Shows top predictions with confidence percentages
5. **Recommendation**: Provides medical advice based on probability

---

## 🤖 Machine Learning Details

- **Algorithm**: Random Forest Classifier
- **Estimators**: 100 trees
- **Features**: 132 symptom features
- **Training**: Full dataset training

---

## 📝 License

This project is for educational and research purposes.

---

## 👨‍💻 Author

**AI Medical System - Graduation Project 2024**

---

## 📞 Support

For issues or questions:
1. Check the about page in the application
2. Review the deployment documentation
3. Ensure all dependencies are installed correctly

---

### Happy Coding! 🚀
