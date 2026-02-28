from fastapi import APIRouter
import joblib
from model_all.database.schema import DiabetesPredictSchema

scaler = joblib.load('model_all/projects_model/diabetes_scalers.pkl')
model = joblib.load('model_all/projects_model/diabetes_log_model.pkl')


diabetes_router = APIRouter(prefix='/diabetes', tags=['Diabetes Predict'])


@diabetes_router.post('/')
async def diabetes_predicted(diabetes: DiabetesPredictSchema):
    diabetes_dict = diabetes.dict()


    features = list(diabetes_dict.values())

    scaled_data = scaler.transform([features])
    diabetes = model.predict_proba(scaled_data)[0]
    probability = float(diabetes[1])
    if probability > 0.5:
        diabetes_label = "Yes"
    else:
        diabetes_label = "No"

    return {
        "diabetes": diabetes_label,
    }
