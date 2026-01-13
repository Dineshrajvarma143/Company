from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.emp_dashboard, name='emp_dashboard'),
    path('hire/<int:id>/', views.hire_employee, name='hire_employee'),
]
