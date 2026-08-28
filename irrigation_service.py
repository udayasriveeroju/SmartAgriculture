"""Irrigation advisory logic based on soil moisture and rainfall expectation."""


def generate_irrigation_advice(soil_moisture, rainfall_expected, crop_stage=None):
    notes = []

    if rainfall_expected == "yes":
        notes.append("Rainfall is expected soon. Consider postponing irrigation.")
    elif soil_moisture is not None and soil_moisture < 30:
        notes.append("Soil moisture is low. Irrigation may be needed.")
    elif soil_moisture is not None and 30 <= soil_moisture <= 70:
        notes.append("Soil moisture is normal. No immediate irrigation required.")
    elif soil_moisture is not None and soil_moisture > 70:
        notes.append("Soil moisture is high. Irrigation is not needed at this time.")

    if crop_stage:
        stage = crop_stage.lower()
        if stage in ("flowering", "fruiting"):
            notes.append(f"Crop is in the {crop_stage} stage, which is sensitive to water stress - monitor closely.")

    notes.append("Note: This recommendation is advisory only and depends on the accuracy of the input data provided.")

    return " ".join(notes)
