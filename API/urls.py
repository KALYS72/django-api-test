from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_all_requests),
    path('ask/', views.ask_question)
]