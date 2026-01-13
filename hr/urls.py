from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.hr_dashboard, name='hr_dashboard'),
    path('recruitment/add/', views.add_candidate, name='add_candidate'),
    path('recruitment/list/', views.candidate_list, name='candidate_list'),
    path('recruitment/update/<int:id>/', views.update_candidate, name='update_candidate'),
]
