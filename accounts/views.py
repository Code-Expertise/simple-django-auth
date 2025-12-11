from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

# Create your views here.

@login_required
def dashboard(request):
    firstname = request.user.first_name or "Guest"
    return render(request, 'dashboard.html', {'firstname': firstname})

@login_required
def edit_profile(request):
    user = request.user
    if request.method == 'POST':
        user.first_name = request.POST.get('first_name', "")
        user.last_name = request.POST.get('last_name', "")
        user.save()
        return redirect('dashboard')
    return render(request, 'edit_profile.html')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()

            user.first_name = request.POST.get('first_name', "")
            user.last_name = request.POST.get('last_name', "")
            user.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})