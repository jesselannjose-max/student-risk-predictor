# 🎓 Student Risk Predictor

A full-stack Django web application that helps teachers and administrators identify students at risk of academic dropout, using a machine learning model trained on real institutional data.

## 📌 Overview

Teachers often notice a struggling student too late. This app pulls a student's attendance and assessment records directly from the database, engineers the relevant features automatically, and runs them through a trained Random Forest classifier to predict a **risk level** (Low / Medium / High) — surfaced through a live, sortable class-wide dashboard.

## ✨ Features

- **Role-based login** — only authenticated teachers/admins can access student data and predictions
- **Full CRUD for students** — add, edit, and delete student records through a clean web UI
- **Automatic feature engineering** — converts raw attendance/assessment records into the exact feature set the ML model expects (no manual data entry for predictions)
- **ML-powered risk prediction** — a Random Forest classifier trained on the [UCI/Kaggle "Predict Students' Dropout and Academic Success"](https://www.kaggle.com/datasets/adilshamim8/predict-students-dropout-and-academic-success) dataset
- **Class-wide risk dashboard** — all students sorted by risk level, color-coded, with prediction confidence shown
- **CSV bulk upload** — import assessment scores in bulk instead of manual entry
- **Prediction history** — every prediction is logged to the database with timestamp and confidence scores
- **Bootstrap UI** — clean, responsive interface

## 🛠️ Tech Stack

- **Backend:** Django 6, Python
- **Machine Learning:** scikit-learn (Random Forest Classifier), pandas, joblib
- **Frontend:** Django Templates + Bootstrap 5
- **Database:** SQLite (development)
- **Model Training:** Google Colab / Jupyter Notebook

## 🖼️ Screenshots

### Class Risk Dashboard
![Dashboard Screenshot](screenshots/dashboard.png)

### Student List & Management
![Student List Screenshot](screenshots/student_list.png)

### Risk Prediction Result
![Prediction Result Screenshot](screenshots/risk_result.png)

### Login Page
![Login Screenshot](screenshots/login.png)


## ⚙️ How It Works

1. A teacher logs in and adds/manages student records (name, roll number, age, scholarship status, etc.)
2. Attendance and assessment scores are recorded per student, per semester
3. When a prediction is requested, the app:
   - Pulls the student's assessment records from the database
   - Calculates pass rate and average grade per semester
   - Scales these against a standard course load to build the 9 features the model expects
   - Feeds them into the trained Random Forest model
   - Returns a risk level (Low / Medium / High) with confidence scores
4. The prediction is saved to the database and shown on both the individual result page and the class-wide dashboard

## 🔗 Live Demo
   [https://student-risk-predictor-ojze.onrender.com](https://student-risk-predictor-ojze.onrender.com)
   > Note: hosted on Render's free tier — the first request after inactivity may take up to 50 seconds to wake up the server.

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/jesselannjose-max/student-risk-predictor.git
cd student-risk-predictor

# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Create an admin/teacher account
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` and log in with the superuser account you created.

## 📊 Model Details

- **Algorithm:** Random Forest Classifier
- **Dataset:** UCI "Predict Students' Dropout and Academic Success" (4,424 records, 36 original features)
- **Selected features:** Age at enrollment, scholarship status, tuition payment status, and 1st/2nd semester curricular units (enrolled, approved, average grade)
- **Target classes:** Mapped to Low Risk / Medium Risk / High Risk (from original Dropout/Enrolled/Graduate labels)

### Known Limitation
The model is sensitive to course-load (units enrolled) as a feature, reflecting patterns in the original training data — a student profile with an unusually low number of recorded assessments may be flagged as higher risk even with strong grades, since low enrollment itself correlates with dropout in the source dataset. To address this, the app assumes a standard course load and scales "approved units" based on the student's actual pass rate, rather than relying on the raw count of recorded entries.

## 📁 Project Structure

```
risk_predictor/
├── manage.py
├── requirements.txt
├── risk_predictor/          # Project settings, URLs
├── students/                 # Main app
│   ├── models.py             # Student, AttendanceRecord, AssessmentScore, RiskPrediction
│   ├── views.py               # CRUD + prediction views
│   ├── forms.py                # Student form, CSV upload form
│   ├── ml_utils.py             # Feature engineering + model inference
│   ├── ml_model/                # Trained model + feature list (.pkl files)
│   └── templates/students/       # Bootstrap-styled templates
```

## 👩‍💻 Author

Jessel Ann Jose
BCA (Honours), Kristu Jyoti College of Management and Technology
[GitHub](https://github.com/jesselannjose-max)
