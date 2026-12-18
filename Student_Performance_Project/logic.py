
def predict_performance(attendance, internal_marks,
                        assignment_marks, previous_marks,
                        study_hours):

    # Input validation
    if not 0 <= attendance <= 100:
        raise ValueError("Attendance must be between 0 and 100")

    if not all(0 <= m <= 100 for m in
               [internal_marks, assignment_marks, previous_marks]):
        raise ValueError("Marks must be between 0 and 100")

    if study_hours < 0:
        raise ValueError("Study hours cannot be negative")

    # Performance calculation
    score = (
        previous_marks * 0.30 +
        internal_marks * 0.30 +
        assignment_marks * 0.20 +
        attendance * 0.10 +
        min(study_hours, 10) * 10 * 0.10
    )

    score = round(score, 2)

    # Performance category
    if score >= 80:
        performance = "Excellent"
    elif score >= 65:
        performance = "Good"
    elif score >= 45:
        performance = "Average"
    else:
        performance = "Poor"

    # Suggestions
    suggestions = []

    if attendance < 75:
        suggestions.append("Improve attendance.")

    if internal_marks < 50:
        suggestions.append("Focus on internal exams.")

    if assignment_marks < 50:
        suggestions.append("Complete assignments regularly.")

    if study_hours < 2:
        suggestions.append("Increase daily study hours.")

    if not suggestions:
        suggestions.append("Maintain your performance.")

    return {
        "predicted_score": score,
        "performance": performance,
        "suggestions": suggestions
    }
