# Real-Time Healthcare Prediction System

This simple project trains a Random Forest model to predict hospital readmission risk and provides both a REST API and a complete web application with multiple pages.

## Files

- `healthcare_data.csv` - sample dataset with patient medical features
- `train_model.py` - trains the model and saves `model.pkl`
- `app.py` - Flask API and web application
- `templates/home.html` - home page with navigation
- `templates/index.html` - prediction dashboard
- `templates/about.html` - about page
- `templates/contact.html` - contact page
- `requirements.txt` - Python dependencies

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Train the model:
   ```bash
   python train_model.py
   ```
3. Start the web application:
   ```bash
   python app.py
   ```

## Usage

- **Home Page**: Visit http://127.0.0.1:5000 for the main landing page
- **Prediction Dashboard**: Visit http://127.0.0.1:5000/predict for the risk predictor
- **About Page**: Visit http://127.0.0.1:5000/about for system information
- **Contact Page**: Visit http://127.0.0.1:5000/contact for contact details
- **API**: POST JSON to http://127.0.0.1:5000/api/predict

## Web Pages

### Home Page (/)
- Welcome message and overview
- Key features showcase
- Call-to-action button to start predictions

### Prediction Dashboard (/predict)
- Interactive form for patient data input
- Real-time risk assessment
- Color-coded results display

### About Page (/about)
- System mission and description
- Technology stack information
- Benefits and features

### Contact Page (/contact)
- Contact information
- Contact form (demo)
- Business hours

## API Usage

POST http://127.0.0.1:5000/api/predict

JSON body:

```json
{
  "age": 67,
  "glucose_level": 180,
  "blood_pressure": 145,
  "bmi": 32,
  "previous_admissions": 3
}
```

## Example response

```json
{
  "prediction": 1,
  "risk_probability": 0.87,
  "message": "High Risk"
}
```
