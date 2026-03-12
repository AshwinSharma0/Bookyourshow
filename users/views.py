from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from movies.models import Movie


# Create your views here.
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm
from.forms import UserRegisterForm,UserupdateForm
from django.shortcuts import render


def home(request):
    movie = Movie.objects.all()
    return render(request, 'users/home.html', {'movies': movie})

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'users/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'users/login.html', {'form': form})
@login_required
def profile(request):
    if request.method == 'POST':
        u_form = UserupdateForm(request.POST,instance = request.POST)
        if u_form.is_valid():
            u_form.save()
            login(request,user)
            return redirect("/profile")
    else:
        u_form = UserupdateForm(instance = request.user)
    return render(request,'users/profile.html',{'u_form':u_form})
@login_required
def reset_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user =request.user,data=request.POST)
        if form.is_valid():
            form.save()
            login(request,user)
            return redirect("/login")
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request,'users/reset_password.html',{'form':form})
    