from django.urls import path
from rest_framework_simplejwt.views import *

from .views import *

urlpatterns = [
    path('register/',RegisterApiView.as_view(),name='register'),
    path('login/',LoginApiView.as_view(),name='login'),
    path('logout/',LogoutApiView.as_view(),name='logout'),
    path('profile/',ProfileApiView.as_view(),name='profile'),

    path('auth/token/',MyTokenObtainPairView.as_view(),name='token'),
    path('auth/token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
    path('auth/token/verify/',TokenVerifyView.as_view(),name='token_verify'),
    path('change-password/', ChangePasswordApiView.as_view(), name='change_password'),


]