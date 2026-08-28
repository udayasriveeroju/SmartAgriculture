"""
Rule-based soil health analysis.

Kept as simple, readable if/else rules rather than a black-box model so
a farmer-facing explanation is always available. Thresholds are general
agronomy guidelines and can be tuned per-region later.
"""


def analyze_soil(moisture, ph, nitrogen, phosphorus, potassium):
    notes = []
    is_alert = False

    # Soil moisture
    if moisture is not None:
        if moisture < 30:
            notes.append("Soil moisture is low. Irrigation may be needed soon.")
        elif moisture > 80:
            notes.append("Soil moisture is very high. Avoid additional irrigation to prevent waterlogging.")
        else:
            notes.append("Soil moisture is within a normal range.")

    # pH value
    if ph is not None:
        if ph < 5.5:
            notes.append("Soil is acidic. Consider liming or an appropriate soil treatment after expert consultation.")
            is_alert = True
        elif ph > 7.5:
            notes.append("Soil is alkaline. Consider soil amendments suited to alkaline conditions.")
            is_alert = True
        else:
            notes.append("Soil pH is in a suitable range for most crops.")

    # Nitrogen (kg/ha, indicative scale)
    if nitrogen is not None:
        if nitrogen < 40:
            notes.append("Nitrogen level is low. Consider appropriate nutrient management (e.g., nitrogen-rich fertilizer).")
            is_alert = True
        elif nitrogen > 120:
            notes.append("Nitrogen level is high. Avoid excess nitrogen application.")
        else:
            notes.append("Nitrogen level looks adequate.")

    # Phosphorus
    if phosphorus is not None:
        if phosphorus < 20:
            notes.append("Phosphorus level is low, which may affect root development. Consider a phosphorus-based fertilizer.")
            is_alert = True
        else:
            notes.append("Phosphorus level looks adequate.")

    # Potassium
    if potassium is not None:
        if potassium < 20:
            notes.append("Potassium level is low, which may affect crop resistance. Consider a potassium-based fertilizer.")
            is_alert = True
        else:
            notes.append("Potassium level looks adequate.")

    summary = " ".join(notes) if notes else "Please provide soil parameters for analysis."

    return {
        "summary": summary,
        "is_alert": is_alert,
        "notes": notes,
    }
