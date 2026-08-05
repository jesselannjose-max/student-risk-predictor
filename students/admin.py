from django.contrib import admin
from .models import Student, AttendanceRecord, AssessmentScore, RiskPrediction

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'student_class', 'admission_year', 'age_at_enrollment', 'scholarship_holder', 'tuition_fees_up_to_date')
    search_fields = ('name', 'roll_no')

@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ('student', 'date', 'present')
    list_filter = ('present', 'date')

@admin.register(AssessmentScore)
class AssessmentScoreAdmin(admin.ModelAdmin):
    list_display = ('student', 'semester', 'subject', 'exam_type', 'marks_obtained', 'max_marks', 'date')
    list_filter = ('semester', 'subject', 'exam_type')

@admin.register(RiskPrediction)
class RiskPredictionAdmin(admin.ModelAdmin):
    list_display = ('student', 'risk_level', 'generated_on')
    list_filter = ('risk_level',)