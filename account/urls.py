from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView

from .views import RegisterUserView

urlpatterns = [
    path('register/', RegisterUserView.as_view()),
    path('login/', TokenObtainPairView.as_view()),
]