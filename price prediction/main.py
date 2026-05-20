from fastapi import FastAPI
import joblib
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# model = joblib.load("model/housemodel.pkl")
model= joblib.load("model/titanicmodel.pkl")

@app.get("/")
def home():
    return {
        "message":"hello ulagam !"
    }

@app.post("/gethome")
def housepredict(data:dict):
    df=pd.DataFrame([data])
    prediction= model.predict(df)
    return{
      "predicted price ": float(prediction[0])
    }

@app.post("/titanicship")
def surviorpredict(data:dict):
    df=pd.DataFrame([data])
    print(df)
    prediction = model.predict(df)
    return{
        "saved Life" : int(prediction[0])
    }