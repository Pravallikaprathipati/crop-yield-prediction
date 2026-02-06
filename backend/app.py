'''from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import pickle

app = FastAPI()

model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

class InputData(BaseModel):
    features: list[float]

@app.post("/predict")
def predict(data: InputData):
    features = np.array(data.features).reshape(1, -1)
    features = scaler.transform(features)
    prediction = model.predict(features)
    return {"predicted_yield": float(prediction[0])}
    '''


from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import numpy as np
import pickle

app = FastAPI()

# load artifacts
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
feature_names = pickle.load(open("features.pkl", "rb"))

# input schema
class InputData(BaseModel):
    area: str
    item: str
    year: int


@app.get("/")
def home():
    return {"message": "Crop Yield Prediction API Running"}


@app.post("/predict")
def predict(data: InputData):
    # create dataframe from input
    input_df = pd.DataFrame([{
        "Area": data.area,
        "Item": data.item,
        "Year": data.year
    }])

    # one-hot encode
    input_encoded = pd.get_dummies(input_df)

    # align with training features
    input_encoded = input_encoded.reindex(columns=feature_names, fill_value=0)

    # IMPORTANT: convert to numpy array
    input_scaled = scaler.transform(input_encoded.values)

    # predict
    prediction = model.predict(input_scaled)

    return {"predicted_yield": float(prediction[0])}
