
def diagnose(symptoms):
    rules = {
        "Fever": "You may have a viral infection.",
        "Cough": "You may have a respiratory infection.",
        "Headache": "You may be experiencing a headache due to stress.",
        "Cold": "You may have a common cold.",
        "Fever,Cough": "Possible flu infection. Consult a doctor."
    }

    key = ",".join(symptoms)

    if key in rules:
        return rules[key]

    for symptom in symptoms:
        if symptom in rules:
            return rules[symptom]

    return "No matching diagnosis found. Please consult a doctor."
