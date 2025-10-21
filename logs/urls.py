from django.urls import path
from .views import CustomTokenObtainPairView, LoginLogListView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('login/', LoginLogListView.as_view(), name='login_logs'),
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair_custom'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
