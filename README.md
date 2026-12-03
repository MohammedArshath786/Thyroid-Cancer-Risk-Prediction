# Thyroid Cancer Risk Prediction

A web application that predicts thyroid cancer risk from patient details using five machine learning models and a majority vote. It is built with **FastAPI** and a simple HTML/CSS/JavaScript frontend.

> **Disclaimer:** This project is for learning and demonstration only. It is not a medical diagnosis tool.

## Features

- Predicts risk with 5 models: Logistic Regression, Decision Tree, Random Forest, Support Vector Machine, and K-Nearest Neighbors
- Combines the models using **majority voting** for the final result
- Shows each model's prediction and which models agree
- Web form with dropdowns filled automatically from the saved label encoders
- REST API built with FastAPI

## Input Features

| Type | Features |
|------|----------|
| Numerical | Age, TSH Level, T3 Level, T4 Level, Nodule Size |
| Categorical | Gender, Country, Ethnicity, Family History, Radiation Exposure, Iodine Deficiency, Smoking, Obesity, Diabetes |

## Tech Stack

- **Language:** Python
- **Backend:** FastAPI, Uvicorn
- **Machine Learning:** scikit-learn, NumPy
- **Frontend:** HTML, CSS, JavaScript (Jinja2 templates)

## Project Structure

```
project/
├── main.py             # FastAPI app and prediction logic
├── class.ipynb         # Model training notebook
├── requirements.txt    # Python dependencies
├── models/             # Trained models (.pkl)
├── encoders/           # Label encoders (.pkl)
├── templates/
│   └── index.html      # Web page
└── static/
    ├── script.js
    └── style.css
```

## How It Works

1. The user enters patient details in the web form.
2. Categorical values are converted to numbers using the saved label encoders.
3. All 5 models make a prediction.
4. The prediction that most models agree on becomes the final result.

## Installation and Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/MohammedArshath786/thyroid-cancer-risk-prediction.git
   cd thyroid-cancer-risk-prediction
   ```

2. **Install the requirements**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the app**
   ```bash
   uvicorn main:app --reload
   ```

4. **Open in your browser:** http://127.0.0.1:8000

5. **🔗 Live Demo:** [https://thyroid-cancer-risk-prediction.onrender.com](https://thyroid-cancer-risk-prediction.onrender.com)

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page with the prediction form |
| GET | `/test` | Checks that the API is running |
| GET | `/options` | Returns dropdown options for categorical fields |
| POST | `/predict` | Returns each model's prediction and the final majority-vote result |

Interactive API docs are available at http://127.0.0.1:8000/docs

## Author

**Mohammed Arshath S**
GitHub: [MohammedArshath786](https://github.com/MohammedArshath786)