from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'roll_no', 'student_class', 'admission_year',
                  'contact_email', 'age_at_enrollment', 'scholarship_holder',
                  'tuition_fees_up_to_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'roll_no': forms.TextInput(attrs={'class': 'form-control'}),
            'student_class': forms.TextInput(attrs={'class': 'form-control'}),
            'admission_year': forms.NumberInput(attrs={'class': 'form-control'}),
            'contact_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'age_at_enrollment': forms.NumberInput(attrs={'class': 'form-control'}),
            'scholarship_holder': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'tuition_fees_up_to_date': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CSVUploadForm(forms.Form):
    csv_file = forms.FileField(
        label='Select CSV file',
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'})
    )