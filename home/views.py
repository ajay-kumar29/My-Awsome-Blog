from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

# Create your views here.

def home(request):
    return render(request,'home/home.html')

def about(request):
    return render(request,'home/about.html')

def contact(request):
    return render(request,'home/contact.html')


def handleSignup(request):

    if request.method == "POST":

        SignupUsername = request.POST['SignupUsername']
        Signupfname = request.POST['Signupfname']
        Signuplname = request.POST['Signuplname']
        Signupemail = request.POST['Signupemail']
        SignupPass1 = request.POST['SignupPass1']
        SignupPass2 = request.POST['SignupPass2']

        # Username validation
        if len(SignupUsername) < 4 or len(SignupUsername) > 15:
            messages.error(request, "Username must be between 4 and 15 characters")

        # Password validation
        if SignupPass1 != SignupPass2:
            messages.error(request, "Passwords do not match")

        # Create user
        else:
            user = User.objects.create_user(
                username=SignupUsername,
                email=Signupemail,
                password=SignupPass1
            )

            user.first_name = Signupfname
            user.last_name = Signuplname
            user.save()
            messages.success(request, "User Created Successfully")

        return redirect('home')
        
    # If not POST
    else:
       return HttpResponse("404 Not Found")

def handleLogin(request):

    if request.method == 'POST':
        LoginUsername =  request.POST['LoginUsername']
        LoginPass =  request.POST['LoginPass']
        user = authenticate(username = LoginUsername, password = LoginPass )
        if user is not None:
            login(request, user)
            messages.success(request, "User Successfully Logged In")
            return redirect('home')
        else:
            messages.error(request, "Invalid Credentials, Please try again")
            return redirect('home')
    else:
        return HttpResponse("404 Not Found")
    

def handleLogout(request):
        logout(request)
        messages.success(request, "User Logged Out Successfully")
        return redirect('home')
    

