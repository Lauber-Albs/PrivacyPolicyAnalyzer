from django.urls import path

from . import views

urlpatterns = [
    # The home page with the analyzer, about and feedback page.
    path('', views.index, name="index"),
    # Results page after analyzation
    path('result/', views.result, name="result"),
    # Failed analyzing page.
    path('result/failed/', views.result_failed, name="result_failed"),
    # Feedback page (ONLY FOR ADMINS)
    path('feedback/submitted/', views.display_feedback, name="display_feedback"),
]