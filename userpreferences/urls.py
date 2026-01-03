from django.urls import path
from . import views


urlpatterns = [
    path('', views.userpreferences, name='userpreferences'),
]