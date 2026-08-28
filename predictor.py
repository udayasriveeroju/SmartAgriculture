"""
Crop disease prediction module.

This module is intentionally structured in two clear stages so a real
trained TensorFlow/Keras model can be dropped in later without touching
any other part of the application:

    1. preprocess_image()  -> OpenCV based preprocessing
    2. predict()            -> returns (label, confidence)

--------------------------------------------------------------------
HOW TO PLUG IN A REAL TRAINED MODEL LATER
--------------------------------------------------------------------
1. Train a Keras model with output classes matching ml_model.labels.CLASS_NAMES.
2. Save it as ml_model/trained_model.h5
3. In predict(), replace the placeholder logic with:

       import tensorflow as tf
       model = tf.keras.models.load_model("ml_model/trained_model.h5")
       processed = preprocess_image(image_path, target_size=(128, 128))
       batch = processed.reshape(1, 128, 128, 3)
       probs = model.predict(batch)[0]
       idx = probs.argmax()
       return CLASS_NAMES[idx], float(probs[idx])

No other file needs to change - services/disease_service.py only calls
predict_disease(image_path).
--------------------------------------------------------------------
"""
import os
import cv2
import numpy as np

from ml_model.labels import CLASS_NAMES


def preprocess_image(image_path, target_size=(128, 128)):
    """
    Load and preprocess a leaf image using OpenCV:
      - read image
      - resize to a fixed size
      - convert BGR -> RGB
      - normalize pixel values to [0, 1]

    Returns a numpy array ready to be fed to a CNN, or None if the
    image could not be read.
    """
    image = cv2.imread(image_path)
    if image is None:
        return None

    image = cv2.resize(image, target_size)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    image = image.astype("float32") / 255.0
    return image


def _placeholder_predict(processed_image):
    """
    PLACEHOLDER prediction logic (no trained model available yet).

    Uses simple color-ratio heuristics on the preprocessed image as a
    stand-in for a real CNN, so the app is fully functional end-to-end
    while a proper TensorFlow/Keras model is being trained:

      - Mostly green, low brown/white/yellow patches -> Healthy
      - High yellow/brown patch ratio                -> Leaf Blight
      - High whitish patch ratio                      -> Powdery Mildew
      - Many small dark specks                        -> Leaf Spot
      - Overall dull/yellowing tone                    -> Bacterial Wilt

    Returns (label, confidence) where confidence is a float in (0, 1).
    """
    r = processed_image[:, :, 0]
    g = processed_image[:, :, 1]
    b = processed_image[:, :, 2]

    green_ratio = float(np.mean((g > r) & (g > b)))
    brown_yellow_ratio = float(np.mean((r > 0.4) & (g > 0.3) & (b < 0.35) & (r >= g)))
    white_ratio = float(np.mean((r > 0.75) & (g > 0.75) & (b > 0.75)))
    dark_spot_ratio = float(np.mean((r < 0.25) & (g < 0.25) & (b < 0.25)))

    scores = {
        "Healthy": green_ratio * 1.5 - brown_yellow_ratio - white_ratio - dark_spot_ratio,
        "Leaf Blight": brown_yellow_ratio * 2,
        "Powdery Mildew": white_ratio * 2.5,
        "Leaf Spot": dark_spot_ratio * 2.5,
        "Bacterial Wilt": brown_yellow_ratio * 1.2 + (1 - green_ratio) * 0.5,
    }

    label = max(scores, key=scores.get)
    best_score = max(scores[label], 0.05)
    total = sum(max(v, 0.01) for v in scores.values())
    confidence = min(0.55 + (best_score / total) * 0.4, 0.97)

    return label, round(confidence, 3)


def predict_disease(image_path):
    """
    Main entry point used by services/disease_service.py.

    Returns a dict: {"label": str, "confidence": float, "error": str|None}
    """
    if not os.path.exists(image_path):
        return {"label": None, "confidence": 0.0, "error": "Image file not found."}

    processed = preprocess_image(image_path)
    if processed is None:
        return {"label": None, "confidence": 0.0, "error": "Could not read image. Please upload a valid image file."}

    label, confidence = _placeholder_predict(processed)

    if label not in CLASS_NAMES:
        label = "Healthy"  # safe fallback

    return {"label": label, "confidence": confidence, "error": None}
