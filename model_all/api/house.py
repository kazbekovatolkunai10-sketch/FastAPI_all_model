import joblib
from fastapi import APIRouter
from model_all.database.schema import HousePredictShema
import numpy as np


neighborhood_list = ['Blueste', 'BrDale', 'BrkSide', 'ClearCr', 'CollgCr', 'Crawfor', 'Edwards', 'Gilbert',
                 'IDOTRR', 'MeadowV', 'Mitchel', 'NAmes', 'NPkVill', 'NWAmes', 'NoRidge', 'NridgHt',
                 'OldTown', 'SWISU', 'Sawyer', 'SawyerW', 'Somerst', 'StoneBr', 'Timber', 'Veenker']

model = joblib.load('model_all/projects_model/house_model2.pkl')
scaler = joblib.load('model_all/projects_model/house_scaler2.pkl')


house_router = APIRouter(prefix="/house", tags=["Predict Price"])


@house_router.post("/")
async def predict_price(house: HousePredictShema):
    house_dict = house.dict()

    new_neighborhood = house_dict.pop('Neighborhood')
    neighborhood1_0 = [
        1 if new_neighborhood == i else 0 for i in  neighborhood_list
    ]


    features = list(house_dict.values()) + neighborhood1_0
    X = np.array(features).reshape(1, -1)

    scaled_data = scaler.transform(X)
    pred = model.predict(scaled_data)

    return {"predicted_price": round(float(pred[0]), 2)}
