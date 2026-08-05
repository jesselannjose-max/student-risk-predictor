import joblib
import os
import pandas as pd

MODEL_DIR = os.path.join(os.path.dirname(__file__), 'ml_model')

model = joblib.load(os.path.join(MODEL_DIR, 'risk_model.pkl'))
feature_names = joblib.load(os.path.join(MODEL_DIR, 'model_features.pkl'))


def predict_risk(student_features: dict):
    input_df = pd.DataFrame([student_features], columns=feature_names)
    prediction = model.predict(input_df)[0]
    probabilities = model.predict_proba(input_df)[0]
    return prediction, dict(zip(model.classes_, probabilities))


def build_features_for_student(student, standard_course_load=6):
    """
    Reads a Student's AssessmentScore records and converts them into
    the 9 features the trained model expects.

    Instead of treating "number of AssessmentScore rows" as the enrolled
    unit count (which depends on how much data entry has been done, not
    the student's actual course load), we assume a standard course load
    per semester and scale 'approved' units based on the student's pass rate.
    This keeps the feature realistic even with partial data entry.
    """
    from .models import AssessmentScore

    def semester_stats(semester):
        scores = AssessmentScore.objects.filter(student=student, semester=semester)
        total_recorded = scores.count()

        if total_recorded == 0:
            return standard_course_load, 0, 0.0

        passed = sum(1 for s in scores if s.marks_obtained >= 0.4 * s.max_marks)
        pass_rate = passed / total_recorded

        avg_grade = sum((s.marks_obtained / s.max_marks) * 20 for s in scores) / total_recorded

        enrolled = standard_course_load
        approved = round(pass_rate * standard_course_load)

        return enrolled, approved, avg_grade

    sem1_enrolled, sem1_approved, sem1_grade = semester_stats(1)
    sem2_enrolled, sem2_approved, sem2_grade = semester_stats(2)

    features = {
        'Age at enrollment': student.age_at_enrollment,
        'Scholarship holder': int(student.scholarship_holder),
        'Tuition fees up to date': int(student.tuition_fees_up_to_date),
        'Curricular units 1st sem (enrolled)': sem1_enrolled,
        'Curricular units 1st sem (approved)': sem1_approved,
        'Curricular units 1st sem (grade)': sem1_grade,
        'Curricular units 2nd sem (enrolled)': sem2_enrolled,
        'Curricular units 2nd sem (approved)': sem2_approved,
        'Curricular units 2nd sem (grade)': sem2_grade,
    }
    return features