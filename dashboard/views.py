from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views import View

@login_required(login_url='/accounts/login/')
def dashboard(request):
    return render(request, 'dashboard/dashboard.html')