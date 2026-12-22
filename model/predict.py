import pandas as pd
import pickle
from fastapi.responses import HTMLResponse

# Import ML Model from pickle file
with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)

# MLFlow Tracks and updates the model version
MODEL_VERSION = '2.0.0'

# Get class labels from model 
class_labels = model.classes_.tolist()

def predict_premium(user_input: dict):
    try:
        input_df = pd.DataFrame([user_input])
        predicted_class = model.predict(input_df)[0]
        
        # Get probabilities for all classes
        probabilities = model.predict_proba(input_df)[0]
        confidence = max(probabilities)

        # Creating mapping
        class_prob = dict(zip(class_labels, map(lambda p: round(p, 4), probabilities)))

        return {
            "predicted_category": predicted_class,
            "confidence": round(confidence*100, 2),
            "class_probabilities": class_prob
        }
    except Exception as e:
        print("Predict Premium Error:", str(e))
        raise HTMLResponse(detail=f'Model Error: {str(e)}', status_code=400)
    