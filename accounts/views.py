from django.shortcuts import render, redirect

from django.contrib.auth.models import User

from django.contrib.auth import authenticate, login, logout


# REGISTER
def register_view(request):

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('/login/')

    return render(request, 'register.html')


# LOGIN
def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']

        user = authenticate(
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/home/')

    return render(request, 'login.html')


# HOME
def home_view(request):

    return render(request, 'home.html')


# LOGOUT
def logout_view(request):

    logout(request)

    return redirect('/login/')