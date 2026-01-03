from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.models import User
import json
from django.views import View
from validate_email import validate_email
from django.contrib import messages
from django.core.mail import EmailMessage
from django.contrib import auth




class EmailValidationView(View):
    def post(self, request):
        data = json.loads(request.body)
        email = data['email']

        if not validate_email(email):
            return JsonResponse({'email_error': 'Email is invalid'}, status=400)
        if User.objects.filter(email=email).exists():
            return JsonResponse({'email_error': 'Email is already taken'}, status=409)
        return JsonResponse({'email_valid': True})





class UsernameValidationView(View):
    def post(self, request):
        data = json.loads(request.body)
        username = data['username']

        if not str(username).isalnum():
            return JsonResponse({'username_error': 'Username should only contain alphanumeric characters'}, status=400)
        if User.objects.filter(username=username).exists():
            return JsonResponse({'username_error': 'Username is already taken'}, status=409)
        return JsonResponse({'username_valid': True})




class RegisterationView(View):
    def get(self, request):
        return render(request, 'accounts/register.html')

    def post(self, request):
        # get user data
        # validate
        # create user account
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        ctx = {
            'fieldValues': request.POST
        }

        if not User.objects.filter(username=username).exists():
            if not User.objects.filter(email=email).exists():

                if len(password) < 6:
                    messages.error(request, "Password must be at least 6 characters")
                    return render(request, 'accounts/register.html', ctx)

                user = User.objects.create_user(username=username, email=email, password=password)
                user.set_password(password)
                user.save()
                messages.success(request, "Account created successfully")
                return render(request, 'accounts/register.html')

        return render(request, 'accounts/register.html')



class LoginView(View):
    def get(self, request):
        return render(request, 'accounts/login.html')
    
    def post(self, request):
        username = request.POST['username']
        password = request.POST['password']

        if username and password:
            user = auth.authenticate(username=username, password=password)

            if user:
                if user.is_active:
                    auth.login(request, user)
                    messages.success(request, "Welcome " + user.username + " you are now logged in")
                    return redirect('dashboard')
                else:
                    messages.error(request, "Account is not active")
                    return render(request, 'accounts/login.html')
            else:
                messages.error(request, "Invalid credentials")
                return render(request, 'accounts/login.html')
        else:
            messages.error(request, "Please fill in all fields")
            return render(request, 'accounts/login.html')



class LogoutView(View):
    def post(self, request):
        auth.logout(request)
        messages.success(request, "You have been logged out")
        return redirect('login')