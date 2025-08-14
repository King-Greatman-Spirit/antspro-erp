# employees/urls.py
from django.urls import path
from . import views

app_name = 'hr'  # Adds namespace

urlpatterns = [
    path('dashboard/', views.hr_dashboard, name='dashboard'),
    path('', views.employee_list, name='employee_list'),
    path('create/', views.employee_create, name='employee_create'),
    path('<int:pk>/', views.employee_detail, name='employee_detail'),
]
