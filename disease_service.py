"""Business logic for crop disease detection."""
import os
import uuid
from werkzeug.utils import secure_filename

from ml_model.predictor import predict_disease
from ml_model.labels import DISEASE_INFO


def allowed_file(filename, allowed_extensions):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_extensions


def save_uploaded_image(file_storage, upload_folder):
    """Save an uploaded image with a unique filename. Returns the filename."""
    original_name = secure_filename(file_storage.filename)
    ext = original_name.rsplit(".", 1)[1].lower()
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    os.makedirs(upload_folder, exist_ok=True)
    file_storage.save(os.path.join(upload_folder, unique_name))
    return unique_name


def analyze_leaf_image(image_path):
    """
    Runs the ML prediction pipeline and attaches human-readable
    recommendation text. Returns a dict ready to store/display.
    """
    result = predict_disease(image_path)

    if result["error"]:
        return result

    label = result["label"]
    info = DISEASE_INFO.get(label, {})

    result["description"] = info.get("description", "")
    result["recommendation"] = info.get("recommendation", "")
    result["severity"] = info.get("severity", "medium")
    result["is_healthy"] = (label == "Healthy")

    return result
