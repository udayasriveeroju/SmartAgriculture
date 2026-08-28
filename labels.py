"""
Disease label metadata.

To add a new crop/disease, add an entry here and (later) retrain the
model to include it as an output class. Nothing else needs to change -
services/disease_service.py reads recommendations from this file.
"""

DISEASE_INFO = {
    "Healthy": {
        "description": "The leaf appears healthy with no visible signs of disease.",
        "recommendation": "Continue regular monitoring, maintain proper irrigation, and follow normal fertilizer schedule.",
        "severity": "low",
    },
    "Leaf Blight": {
        "description": "Brownish patches with yellow margins, often caused by fungal infection.",
        "recommendation": "Remove and destroy affected leaves. Avoid overhead irrigation. Consider a recommended fungicide after consulting a local agriculture officer.",
        "severity": "high",
    },
    "Powdery Mildew": {
        "description": "White powdery fungal growth on leaf surfaces, common in humid conditions.",
        "recommendation": "Improve air circulation between plants, avoid excess nitrogen fertilizer, and monitor humidity closely.",
        "severity": "medium",
    },
    "Leaf Spot": {
        "description": "Small dark circular spots scattered across the leaf surface.",
        "recommendation": "Remove infected leaves, avoid wetting foliage while watering, and rotate crops each season.",
        "severity": "medium",
    },
    "Bacterial Wilt": {
        "description": "Wilting and yellowing of leaves due to bacterial infection in vascular tissue.",
        "recommendation": "Uproot and destroy severely infected plants to prevent spread. Practice crop rotation and use disease-free seeds.",
        "severity": "high",
    },
}

CLASS_NAMES = list(DISEASE_INFO.keys())
