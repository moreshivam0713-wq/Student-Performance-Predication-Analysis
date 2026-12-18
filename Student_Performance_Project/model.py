
import pandas as pd

data = {
    "study_hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "attendance": [40, 50, 55, 60, 70, 75, 80, 90],
    "previous_marks": [30, 40, 45, 50, 60, 65, 70, 85]
}

df = pd.DataFrame(data)

def predict_performance(study_hours, attendance, marks):

    score = (study_hours * 5) + (attendance * 0.3) + (marks * 0.2)

    if score >= 50:
        return "High"
    elif score >= 35:
        return "Medium"
    else:
        return "Low"

print("Student Performance Prediction")

result = predict_performance(6, 80, 70)

print("Predicted Performance:", result)
