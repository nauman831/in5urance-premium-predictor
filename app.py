from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from schema.user_schema import UserInput
from schema.predict_response import PredictionResponse
from model.predict import MODEL_VERSION, model, predict_premium

app = FastAPI()

@app.get('/')
def home():
    return {'message': "Insurance Premium Prediction API."}

# Platforms like AWS use this endpoint to check status
@app.get('/health')
def health_check():
    return {
        'status': 'OK', 
        'version': MODEL_VERSION,
        'model_loaded': True if model is not None else False
    }


@app.post('/predict', response_model=PredictionResponse)
def PredictPermium(data: UserInput):
    try:
        user_input = {
            'bmi': data.bmi,
            'age_group': data.age_group,
            'city_tier': data.city_tier,
            'occupation': data.occupation,
            'income_lpa': data.income_lpa,
            'lifestyle_risk': data.lifestyle_risk
        }
        prediction = predict_premium(user_input)
        return JSONResponse(content={'Insurance_category': prediction}, status_code=200)
    except Exception as e:
        print('Error:', str(e))
        return HTTPException(detail='Error in Predicting premium.', status_code=400)


