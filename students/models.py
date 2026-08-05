from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, unique=True)
    student_class = models.CharField(max_length=50)
    admission_year = models.IntegerField()
    contact_email = models.EmailField(blank=True)
    age_at_enrollment = models.IntegerField(default=18)
    scholarship_holder = models.BooleanField(default=False)
    tuition_fees_up_to_date = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.roll_no})"


class AttendanceRecord(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    date = models.DateField()
    present = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.student.name} - {self.date} - {'Present' if self.present else 'Absent'}"


class AssessmentScore(models.Model):
    SEMESTER_CHOICES = [(1, '1st Semester'), (2, '2nd Semester')]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='scores')
    semester = models.IntegerField(choices=SEMESTER_CHOICES, default=1)
    subject = models.CharField(max_length=100)
    exam_type = models.CharField(max_length=50)
    marks_obtained = models.FloatField()
    max_marks = models.FloatField()
    date = models.DateField()

    def __str__(self):
        return f"{self.student.name} - Sem{self.semester} - {self.subject} - {self.marks_obtained}/{self.max_marks}"


class RiskPrediction(models.Model):
    RISK_LEVELS = [
        ('Low Risk', 'Low Risk'),
        ('Medium Risk', 'Medium Risk'),
        ('High Risk', 'High Risk'),
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='risk_predictions')
    risk_level = models.CharField(max_length=20, choices=RISK_LEVELS)
    generated_on = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.student.name} - {self.risk_level} ({self.generated_on.date()})"