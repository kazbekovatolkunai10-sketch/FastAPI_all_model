from fastapi import APIRouter
import joblib
from model_all.database.schema import TitanicSchema
model = joblib.load('model_all/projects_model/models_titanic.pkl')
scaler = joblib.load('model_all/projects_model/scalers_titanic.pkl')

titanic_router = APIRouter(prefix='/titanic', tags=['Titanic Predict'])


@titanic_router.post('/', response_model=dict)
async def person_lives(titanic: TitanicSchema):
    titanic_dict = titanic.dict()

    person_sex = titanic_dict.pop('Sex')
    person_sex_1_0 = [
    1 if person_sex  == 'male' else 0
    ]

    person_embarked = titanic_dict.pop('embarked')
    person_embarked_1_0 = [
        1 if person_embarked == 'Q' else 0,
        1 if person_embarked == 'S' else 0
    ]


    titanic_data = (list(titanic_dict.values()) + person_sex_1_0 + person_embarked_1_0 )

    scaler_data = scaler.transform([titanic_data])
    pred = model.predict(scaler_data)[0]
    answer = 'alive' if pred == 1 else 'drowed'
    return {'Answer': answer}
