from django.urls import path
from . import views


urlpatterns = [
    path('register',views.registeracc,name="register"),
    path('login/', views.loginacc, name='login'),
    path('ceo/dashboard/', views.ceo_dashboard, name='ceo_dashboard'),
    path('logout/', views.logoutacc, name='logout'),

]