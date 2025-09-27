from django.urls import path
from . import views

app_name = 'symptomedmatcher'

urlpatterns = [
    path('', views.symptom_checker, name='symptom_checker'),
    path('about/', views.about, name='about'),  # Corrected to use name instead of namespace
]