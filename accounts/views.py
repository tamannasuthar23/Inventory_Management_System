import re
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Sum
from datetime import date

from .models import Shop
from dashboard.models import StoreSetting
from products.models import Product, Category
from sales.models import SaleOrder

def register(request):
    if request.method == "POST":
        shop_name = request.POST.get('shop_name', '').strip()
        owner_name = request.POST.get('owner_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        shop_type = request.POST.get('shop_type', '')

        # Blank field checks
        if not shop_name:
            messages.error(request, "Shop name is required.")
            return render(request, 'accounts/register.html')
        if not owner_name:
            messages.error(request, "Owner name is required.")
            return render(request, 'accounts/register.html')
        if not email:
            messages.error(request, "Email address is required.")
            return render(request, 'accounts/register.html')
        if not phone:
            messages.error(request, "Phone number is required.")
            return render(request, 'accounts/register.html')
        if not shop_type or shop_type not in ['GROCERY', 'ELECTRONICS']:
            messages.error(request, "Please select a valid shop type.")
            return render(request, 'accounts/register.html')

        # Email format check
        if not re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
            messages.error(request, "Enter a valid email address.")
            return render(request, 'accounts/register.html')

        # Phone number check (7-15 digits)
        phone_clean = re.sub(r'[\s\-\+]', '', phone)
        if not phone_clean.isdigit() or not (7 <= len(phone_clean) <= 15):
            messages.error(request, "Enter a valid phone number (7-15 digits).")
            return render(request, 'accounts/register.html')

        # Password checks
        if len(password) < 6:
            messages.error(request, "Password must be at least 6 characters.")
            return render(request, 'accounts/register.html')
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'accounts/register.html')

        # Duplicate email check
        if User.objects.filter(email=email).exists():
            messages.error(request, "This email is already registered. Please login.")
            return render(request, 'accounts/register.html')

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=owner_name
        )

        Shop.objects.create(
            user=user,
            shop_name=shop_name,
            owner_name=owner_name,
            phone_number=phone
        )

        store_settings = StoreSetting.get_settings(user)
        store_settings.shop_name = shop_name
        store_settings.shop_type = shop_type
        store_settings.save()

        messages.success(request, "Registration successful! Please login.")
        return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        user = authenticate(request, username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid email or password.")
            # render instead of redirect so CSRF token stays fresh
            return render(request, 'accounts/login.html')

    return render(request, 'accounts/login.html')


def forget_password(request):
    if request.method == "POST":
        email = request.POST['email']
        new_password = request.POST['new_password']
        confirm_password = request.POST['confirm_password']

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'accounts/forget_password.html')

        try:
            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()
            update_session_auth_hash(request, user) # Added this line based on the instruction's implied change
            messages.success(request, "Password reset successful. Please login.")
            return redirect('login')

        except User.DoesNotExist:
            messages.error(request, "Email not found.")
            return render(request, 'accounts/forget_password.html')

    return render(request, 'accounts/forget_password.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
