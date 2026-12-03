from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from pathlib import Path
from collections import Counter

import pickle
import numpy as np 



# ============================================================
# PROJECT PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

MODEL_DIR = BASE_DIR / "models"
ENCODER_DIR = BASE_DIR / "encoders"
TEMPLATE_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Thyroid Cancer Risk Prediction",
    description="Multi Model Thyroid Cancer Risk Prediction System",
    version="1.0.0"
)


# ============================================================
# STATIC FILES
# ============================================================

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)


# ============================================================
# JINJA2 TEMPLATES
# ============================================================

templates = Jinja2Templates(
    directory=str(TEMPLATE_DIR)
)


# ============================================================
# LOAD PICKLE FUNCTION
# ============================================================

def load_pickle(file_path):

    with open(file_path, "rb") as file:
        return pickle.load(file)


# ============================================================
# LOAD MODELS
# ============================================================

lr_model = load_pickle(
    MODEL_DIR / "lr.pkl"
)

dt_model = load_pickle(
    MODEL_DIR / "drc.pkl"
)

rf_model = load_pickle(
    MODEL_DIR / "rfc.pkl"
)

svm_model = load_pickle(
    MODEL_DIR / "svc.pkl"
)

knn_model = load_pickle(
    MODEL_DIR / "knn.pkl"
)


# ============================================================
# LOAD LABEL ENCODERS
# ============================================================

l1 = load_pickle(
    ENCODER_DIR / "l1.pkl"
)

l2 = load_pickle(
    ENCODER_DIR / "l2.pkl"
)

l3 = load_pickle(
    ENCODER_DIR / "l3.pkl"
)

l4 = load_pickle(
    ENCODER_DIR / "l4.pkl"
)

l5 = load_pickle(
    ENCODER_DIR / "l5.pkl"
)

l6 = load_pickle(
    ENCODER_DIR / "l6.pkl"
)

l7 = load_pickle(
    ENCODER_DIR / "l7.pkl"
)

l8 = load_pickle(
    ENCODER_DIR / "l8.pkl"
)

l9 = load_pickle(
    ENCODER_DIR / "l9.pkl"
)


# ============================================================
# HOME PAGE
# ============================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# ============================================================
# TEST API
# ============================================================

@app.get("/test")
async def test():

    return {
        "status": "success",
        "message": "Thyroid Cancer Prediction API is running"
    }


# ============================================================
# GET DROPDOWN OPTIONS
# ============================================================

@app.get("/options")
async def get_options():

    return {

        "Gender": l1.classes_.tolist(),

        "Country": l2.classes_.tolist(),

        "Ethnicity": l3.classes_.tolist(),

        "Family_History": l4.classes_.tolist(),

        "Radiation_Exposure": l5.classes_.tolist(),

        "Iodine_Deficiency": l6.classes_.tolist(),

        "Smoking": l7.classes_.tolist(),

        "Obesity": l8.classes_.tolist(),

        "Diabetes": l9.classes_.tolist()
    }


# ============================================================
# PREDICTION
# ============================================================

@app.post("/predict")
async def predict(data: dict):

    try:

        # ====================================================
        # NUMERICAL FEATURES
        # ====================================================

        age = float(data["Age"])

        tsh_level = float(
            data["TSH_Level"]
        )

        t3_level = float(
            data["T3_Level"]
        )

        t4_level = float(
            data["T4_Level"]
        )

        nodule_size = float(
            data["Nodule_Size"]
        )


        # ====================================================
        # CATEGORICAL FEATURES
        # ====================================================

        gender = data["Gender"]

        country = data["Country"]

        ethnicity = data["Ethnicity"]

        family_history = data["Family_History"]

        radiation_exposure = data[
            "Radiation_Exposure"
        ]

        iodine_deficiency = data[
            "Iodine_Deficiency"
        ]

        smoking = data["Smoking"]

        obesity = data["Obesity"]

        diabetes = data["Diabetes"]


        # ====================================================
        # ENCODE CATEGORICAL FEATURES
        # ====================================================

        gender_encoded = l1.transform(
            [gender]
        )[0]

        country_encoded = l2.transform(
            [country]
        )[0]

        ethnicity_encoded = l3.transform(
            [ethnicity]
        )[0]

        family_history_encoded = l4.transform(
            [family_history]
        )[0]

        radiation_encoded = l5.transform(
            [radiation_exposure]
        )[0]

        iodine_encoded = l6.transform(
            [iodine_deficiency]
        )[0]

        smoking_encoded = l7.transform(
            [smoking]
        )[0]

        obesity_encoded = l8.transform(
            [obesity]
        )[0]

        diabetes_encoded = l9.transform(
            [diabetes]
        )[0]


        # ====================================================
        # FEATURE ORDER
        #
        # MUST BE EXACTLY THE SAME AS TRAINING
        # ====================================================

        features = np.array([

            [

                age,

                gender_encoded,

                country_encoded,

                ethnicity_encoded,

                family_history_encoded,

                radiation_encoded,

                iodine_encoded,

                smoking_encoded,

                obesity_encoded,

                diabetes_encoded,

                tsh_level,

                t3_level,

                t4_level,

                nodule_size

            ]

        ])


        # ====================================================
        # PREDICTIONS
        # ====================================================

        lr_prediction = lr_model.predict(
            features
        )[0]

        dt_prediction = dt_model.predict(
            features
        )[0]

        rf_prediction = rf_model.predict(
            features
        )[0]

        svm_prediction = svm_model.predict(
            features
        )[0]

        knn_prediction = knn_model.predict(
            features
        )[0]


        # ====================================================
        # STORE ALL PREDICTIONS
        # ====================================================

        predictions = {

            "Logistic Regression":
                str(lr_prediction),

            "Decision Tree":
                str(dt_prediction),

            "Random Forest":
                str(rf_prediction),

            "Support Vector Machine":
                str(svm_prediction),

            "K-Nearest Neighbors":
                str(knn_prediction)

        }


        # ====================================================
        # MAJORITY VOTING
        # ====================================================

        votes = list(
            predictions.values()
        )

        vote_count = Counter(votes)


        # ====================================================
        # FINAL RESULT
        # ====================================================

        final_prediction = (
            vote_count.most_common(1)[0][0]
        )

        majority_votes = (
            vote_count[final_prediction]
        )


        # ====================================================
        # FIND SUPPORTING MODELS
        # ====================================================

        supporting_models = []

        for model, prediction in predictions.items():

            if prediction == final_prediction:

                supporting_models.append(model)


        # ====================================================
        # EXPLANATION
        # ====================================================

        supporting_model_text = ", ".join(
            supporting_models
        )

        explanation = (

            f"{majority_votes} out of 5 models "
            f"predicted '{final_prediction}'. "

            f"The models supporting this result are: "
            f"{supporting_model_text}. "

            f"Therefore, the majority voting result "
            f"is '{final_prediction}'."

        )


        # ====================================================
        # RETURN RESULT
        # ====================================================

        return {

            "success": True,

            "predictions": predictions,

            "vote_count": dict(
                vote_count
            ),

            "final_prediction":
                final_prediction,

            "majority_votes":
                majority_votes,

            "supporting_models":
                supporting_models,

            "explanation":
                explanation

        }


    except Exception as e:

        return {

            "success": False,

            "error": str(e)

        }