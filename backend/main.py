from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd
import os

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI(title="Mismatch Clothes Diagnosis API")

# Enable CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files from the frontend build
# We'll check if the dist folder exists
frontend_path = os.path.join(os.getcwd(), "frontend", "dist")
if os.path.exists(frontend_path):
    app.mount("/assets", StaticFiles(directory=os.path.join(frontend_path, "assets")), name="assets")

@app.get("/")
def read_root():
    index_file = os.path.join(frontend_path, "index.html")
    if os.path.exists(index_file):
        return FileResponse(index_file)
    return {"message": "Welcome! Backend is running. Frontend build not found at " + frontend_path}

# Load Model
MODEL_PATH = "backend/model/mismatch_model.joblib"
ENCODERS_PATH = "backend/model/encoders.joblib"

class DiagnosisRequest(BaseModel):
    color1: str
    material1: str
    style1: str
    color2: str
    material2: str
    style2: str
    occasion: str

@app.get("/")
def read_root():
    return {"message": "Welcome to Mismatch Clothes Diagnosis System API"}

@app.post("/diagnose")
async def diagnose(req: DiagnosisRequest):
    if not os.path.exists(MODEL_PATH) or not os.path.exists(ENCODERS_PATH):
        raise HTTPException(status_code=503, detail="Model not yet trained/available")
    
    model = joblib.load(MODEL_PATH)
    le_dict = joblib.load(ENCODERS_PATH)
    
    try:
        # Prepare input
        input_data = {
            "color1": req.color1,
            "material1": req.material1,
            "style1": req.style1,
            "color2": req.color2,
            "material2": req.material2,
            "style2": req.style2,
            "occasion": req.occasion
        }
        
        df = pd.DataFrame([input_data])
        
        # Encode
        for col, le in le_dict.items():
            if input_data[col] not in le.classes_:
                # Use a default or handle unknown (for demo, just pick the first class)
                df[col] = le.transform([le.classes_[0]])[0]
            else:
                df[col] = le.transform([input_data[col]])[0]
        
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0][1]
        
        return {
            "is_match": bool(prediction),
            "match_score": float(probability),
            "diagnosis": "Great Match!" if prediction else "Mismatch Detected"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
