from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from .forms import RegistrationForm, LoginForm
from .models import UserProfile
from django.contrib.auth.models import User


@require_http_methods(["GET", "POST"])
def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = RegistrationForm()

    return render(request, 'users/register.html', {'form': form})


@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()

    return render(request, 'users/login.html', {'form': form})


@login_required
@require_http_methods(["POST"])
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')


@login_required
def profile(request):
    user_profile = request.user.profile
    bookings_count = request.user.bookings.filter(status='confirmed').count()

    context = {
        'user_profile': user_profile,
        'bookings_count': bookings_count,
    }
    return render(request, 'users/profile.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def admin_users_list(request):
    if not request.user.profile.is_admin:
        messages.error(request, 'Access denied.')
        return redirect('dashboard')

    users = User.objects.all().order_by('-date_joined')
    
    context = {
        'users': users,
    }
    return render(request, 'users/admin_users_list.html', context)
