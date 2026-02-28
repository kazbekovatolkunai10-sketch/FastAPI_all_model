from fastapi import APIRouter
import joblib
from model_all.database.schema import AvacadoSchema


model = joblib.load('model_all/projects_model/avacodo_log_model.pkl')
scaler = joblib.load('model_all/projects_model/avacado_scalers.pkl')

avacado_router = APIRouter(prefix='/avacado', tags=['Avacado Predict'])


@avacado_router.post('/', response_model=dict)
async def avacado_photo(avacado: AvacadoSchema):
    avacado_dict =avacado.dict()

    avacado_color = avacado_dict.pop('color_category')
    avacado_color_1_0 = [
        1 if avacado_color == 'dark_green' else 0,
        1 if avacado_color == 'green' else 0,
        1 if avacado_color == 'purple' else 0
    ]


    avacado_data = (list(avacado_dict.values()) + avacado_color_1_0 )

    scaled_data = scaler.transform([avacado_data])
    pred = model.predict(scaled_data)[0]
    labels = {
        0: 'hard',
        1: 'pre-conditioned',
        2: 'breaking',
        3: 'firm-ripe',
        4: 'ripe',
        5: 'overripe'
    }

    pred_label = labels[int(pred)]
    return {'predict': pred_label}


