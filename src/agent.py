
import numpy as np

from src.training import train_model
from src.fuzzy_logic import classify_performance


class StudentAdvisorAgent:

    def __init__(self):

        # Train the ML model
        (
            self.model,
            self.X_min,
            self.X_max,
            self.test_mse,
            self.y_test,
            self.test_predictions
        ) = train_model()

    def analyze_student(
        self,
        study_hours,
        attendance,
        previous_marks,
        assignment_completion
    ):

        # Collect student information
        student_data = np.array([[
            study_hours,
            attendance,
            previous_marks,
            assignment_completion
        ]], dtype=float)

        # Normalize student data
        student_data = (
            student_data - self.X_min
        ) / (
            self.X_max - self.X_min
        )

        # Predict marks
        predicted_marks = self.model.predict(student_data)[0]

        # Keep marks between 0 and 100
        predicted_marks = np.clip(predicted_marks, 0, 100)

        # Fuzzy Logic classification
        performance, advice = classify_performance(
            predicted_marks
        )

        # Return final report
        return {
            "predicted_marks": round(float(predicted_marks), 2),
            "performance": performance,
            "advice": advice
        }
