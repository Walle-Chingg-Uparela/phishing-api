from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Model import predict_proba  

# Crear app UNA sola vez
app = FastAPI(title="Phishing Detection API")

# 👉 CORS debe ir justo después
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoint raíz
@app.get("/")
def home():
    return {"mensaje": "API funcionando correctamente"}

# Endpoint de predicción
@app.get("/predict")
def predict(url: str):
    resultado = predict_proba(url)
    return {
        "url": url,
        "probabilidad_phishing": resultado
    }