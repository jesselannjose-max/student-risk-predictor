from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('add/', views.student_create, name='student_create'),
    path('<int:student_id>/edit/', views.student_edit, name='student_edit'),
    path('<int:student_id>/delete/', views.student_delete, name='student_delete'),
    path('upload-scores/', views.upload_scores_csv, name='upload_scores_csv'),
    path('predict/<int:student_id>/', views.predict_student_risk, name='predict_risk'),
    path('dashboard/', views.risk_dashboard, name='risk_dashboard'),
]