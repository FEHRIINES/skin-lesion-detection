from fastapi import FastAPI, File, UploadFile

app = FastAPI()

classes = ['nv','mel','bkl','bcc','akiec','vasc','df']

@app.get("/")
def home():
    return {"message": "API Skin Lesion OK"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    # (simulation IA pour l'instant)
    return {
        "class": "mel",
        "confidence": 90.0
    }