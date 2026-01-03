from django.urls import path
from django.views.decorators.csrf import csrf_exempt

from .views import RegisterationView, UsernameValidationView, EmailValidationView, LoginView, LogoutView



urlpatterns = [
    path('register/', csrf_exempt(RegisterationView.as_view()), name='register'),
    path('login/', csrf_exempt(LoginView.as_view()), name='login'),
    path('logout/', csrf_exempt(LogoutView.as_view()), name='logout'),
    path('validate-username/', csrf_exempt(UsernameValidationView.as_view()), name='validate-username'),
    path('validate-email/', csrf_exempt(EmailValidationView.as_view()), name='validate-email'),
]