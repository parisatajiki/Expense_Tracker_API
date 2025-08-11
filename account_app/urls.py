from django.urls import path
from .views import UserRegister
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView


#/user/
urlpatterns = [
    path('register', UserRegister.as_view(), name='register'),
    path('token', TokenObtainPairView.as_view(), name='token_login'),
    path('refresh', TokenRefreshView.as_view(), name='token_refresh'),
]