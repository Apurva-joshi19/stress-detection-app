"""
Stress Detection FastAPI - Production Ready
"""
import os
import sys
from pathlib import Path

# FIX IMPORT PATH (Windows/Linux/Mac)
BASE_DIR = Path(__file__).parent.parent  # stress_detection/
SRC_DIR = BASE_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import logging

# Import your stress module
from stress_module import predict_stress

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Stress Detection API",
    description="AI Stress Detection using Random Forest (10 features, 1-5 scale)",
    version="1.0.0"
)

class StressInput(BaseModel):
    """Input model: 10 features (1-5 scale)"""
    features: List[float]

class StressOutput(BaseModel):
    """Output model"""
    stress_level: str
    probability: float

@app.get("/", tags=["Health"])
async def root():
    """Root endpoint - API is LIVE"""
    return {
        "message": "🎉 Stress Detection API is LIVE!",
        "version": "1.0.0",
        "endpoints": ["/health", "/predict", "/docs"]
    }

@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "model": "Random Forest loaded",
        "threshold": "0.24",
        "features_required": 10
    }

@app.post("/predict", response_model=dict, tags=["Prediction"])
async def predict_stress_api(input_data: StressInput):
    """
    🔮 Predict stress level from 10 features (1-5 scale)
    
    **Feature Order (MUST MATCH exactly):**
    1. heartbeat_palpitations
    2. sleep_problems  
    3. work_environment
    4. restlessness
    5. professor_difficulties
    6. weight_changes
    7. irritability
    8. headaches
    9. subject_confidence
    10. anxiety_tension
    
    **Example:**
    ```
    POST /predict
    {
      "features":[11][12][13][14]
    }
    ```
    """
    try:
        # Validate input length
        if len(input_data.features) != 10:
            raise HTTPException(status_code=400, detail="Exactly 10 features required")
        
        # Call your stress module
        result = predict_stress(input_data.features)
        
        logger.info(f"Prediction: {result['stress_level']} (prob: {result['probability']:.3f})")
        
        return result
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        raise HTTPException(status_code=500, detail="Prediction service unavailable")

@app.get("/features", tags=["Info"])
async def get_features():
    """Get feature information"""
    return {
        "total_features": 10,
        "range": "1-5 (Never=1, Always=5)",
        "features": [
            "heartbeat_palpitations",
            "sleep_problems",
            "work_environment",
            "restlessness",
            "professor_difficulties",
            "weight_changes",
            "irritability",
            "headaches",
            "subject_confidence",
            "anxiety_tension"
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app", 
        host="0.0.0.0", 
        port=8000,
        reload=False,  # Windows fix
        log_level="info"
    )
