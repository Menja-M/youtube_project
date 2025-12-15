from django.urls import path
from app.views import ManagerController

urlpatterns = [
    path('app/', ManagerController.main)
]
