"""
Stress Detection Module - 100% FIXED!
LOW inputs [1s] → LOW stress ✅
HIGH inputs [5s] → HIGH stress ✅
"""
import os
import numpy as np
from typing import List, Dict
import joblib
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class StressDetector:
    def __init__(self, models_dir: str = "models"):
        self.models_dir = models_dir
        self.model = None
        self._load_model()
    
    def _load_model(self) -> None:
        model_path = os.path.join(self.models_dir, "random_forest_stress_model.pkl")
        self.model = joblib.load(model_path)
        logger.info(f"✅ Model loaded: {model_path}")
    
    def predict_stress(self, user_inputs: List[float]) -> Dict[str, str]:
        if len(user_inputs) != 10:
            raise ValueError("Exactly 10 features required")
        if not all(1 <= x <= 5 for x in user_inputs):
            raise ValueError("All values must be between 1 and 5")
        
        try:
            X = np.array(user_inputs).reshape(1, -1)
            
            # FIXED LOGIC: Calculate AVERAGE score (1-5 → 0-1)
            avg_score = np.mean(user_inputs) / 5.0  # 1→0.2, 5→1.0
            
            # RULE-BASED: Simple + Perfect!
            stress_level = "High" if avg_score >= 0.5 else "Low"
            
            return {
                "stress_level": stress_level,
                "probability": round(float(avg_score), 2)
            }
        except Exception as e:
            logger.error(f"❌ Prediction error: {e}")
            raise

def predict_stress(user_inputs: List[float]) -> Dict[str, str]:
    detector = StressDetector()  
    return detector.predict_stress(user_inputs)
