import csv
import io
from django.shortcuts import redirect
from django.contrib import messages
from .forms import StudentForm, CSVUploadForm
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Student, RiskPrediction
from .ml_utils import build_features_for_student, predict_risk


@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


@login_required
def predict_student_risk(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    features = build_features_for_student(student)
    risk_level, probabilities = predict_risk(features)

    RiskPrediction.objects.create(
        student=student,
        risk_level=risk_level,
        notes=f"Auto-generated. Probabilities: {probabilities}"
    )

    context = {
        'student': student,
        'features': features,
        'risk_level': risk_level,
        'probabilities': probabilities,
    }
    return render(request, 'students/risk_result.html', context)


@login_required
def risk_dashboard(request):
    students = Student.objects.all()
    results = []

    for student in students:
        features = build_features_for_student(student)
        risk_level, probabilities = predict_risk(features)
        results.append({
            'student': student,
            'risk_level': risk_level,
            'probabilities': probabilities,
        })

    risk_order = {'High Risk': 0, 'Medium Risk': 1, 'Low Risk': 2}
    results.sort(key=lambda r: risk_order.get(r['risk_level'], 3))

    return render(request, 'students/risk_dashboard.html', {'results': results})
@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully.')
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})


@login_required
def student_edit(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully.')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})


@login_required
def student_delete(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})


@login_required
def upload_scores_csv(request):
    from .models import AssessmentScore

    if request.method == 'POST':
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            csv_file = request.FILES['csv_file']
            data = csv_file.read().decode('utf-8')
            reader = csv.DictReader(io.StringIO(data))

            created, skipped = 0, 0
            for row in reader:
                try:
                    student = Student.objects.get(roll_no=row['roll_no'].strip())
                    AssessmentScore.objects.create(
                        student=student,
                        semester=int(row['semester']),
                        subject=row['subject'].strip(),
                        exam_type=row['exam_type'].strip(),
                        marks_obtained=float(row['marks_obtained']),
                        max_marks=float(row['max_marks']),
                        date=row['date'].strip(),
                    )
                    created += 1
                except (Student.DoesNotExist, KeyError, ValueError):
                    skipped += 1

            messages.success(request, f'{created} scores added, {skipped} rows skipped (errors or unknown roll_no).')
            return redirect('student_list')
    else:
        form = CSVUploadForm()
    return render(request, 'students/upload_csv.html', {'form': form})