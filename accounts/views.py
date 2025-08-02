from django.contrib.auth import login, authenticate, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.template.loader import render_to_string
from .models import User, EmailOTP
import random
import os
from django.contrib.auth.views import PasswordResetView

from .forms import (
    LoginForm, 
    CustomUserCreationForm, 
    OTPRequestForm, 
    OTPVerificationForm, 
    NewPasswordForm
)

User = get_user_model()
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL", settings.DEFAULT_FROM_EMAIL)

# -------------------- REGISTER --------------------
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            # Create user but don't activate yet
            user = form.save(commit=False)
            user.is_active = False
            user.save()

            # Delete any existing OTPs for this user
            EmailOTP.objects.filter(user=user).delete()

            # Generate a new OTP
            otp = str(random.randint(100000, 999999))

            # Save OTP to database
            EmailOTP.objects.create(user=user, otp_code=otp)

            # Send OTP to user's email
            send_mail(
                'Verify your AntsPro Account',
                f'Your OTP is: {otp}',
                settings.DEFAULT_FROM_EMAIL,   # Loaded from .env via settings.py
                [user.email],
                fail_silently=False
            )

            # Store user ID in session for verification
            request.session['unverified_user_id'] = user.id

            messages.success(request, 'Account created. Check your email for the OTP.')
            return redirect('verify_otp', user_id=user.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = CustomUserCreationForm()

    return render(request, 'registration/register.html', {'form': form})


# -------------------- LOGIN --------------------
def login_view(request):
    department = request.GET.get('dept', '').lower()
    department_labels = {
        'hr': 'Human Resource Login',
        'ops': 'Operations Login',
        'payroll': 'Payroll Login',
        'helpdesk': 'Helpdesk Login',
    }

    login_heading = department_labels.get(department, 'Login')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            if user.role == 'HR':
                return redirect('employees:employee_list')
            elif user.role == 'PAYROLL':
                return redirect('payroll:dashboard')
            elif user.role == 'HELPDESK':
                return redirect('helpcenter:index')
            elif user.role == 'OPS':
                return redirect('operations:project_list')
            else:
                return redirect('core:dashboard')
        else:
            messages.error(request, 'Invalid login credentials')
    else:
        form = LoginForm()

    return render(request, 'registration/login.html', {
        'form': form,
        'login_heading': login_heading
    })


# -------------------- LOGOUT --------------------
@login_required
def logout_view(request):
    logout(request)
    return redirect('login')


# -------------------- VERIFY OTP --------------------
def verify_otp(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        otp_input = request.POST.get('otp', '').strip()

        # Get the most recent matching OTP
        otp_record = EmailOTP.objects.filter(user=user, otp_code=otp_input).order_by('-created_at').first()

        if otp_record and otp_record.is_valid():
            # ✅ OTP is valid
            user.is_active = True
            user.save()

            # Delete OTP (optional cleanup)
            otp_record.delete()

            # Clean up session
            if 'unverified_user_id' in request.session:
                del request.session['unverified_user_id']

            # ✅ Success message and redirect to login
            messages.success(request, '✅ OTP verified successfully. You can now log in.')
            return redirect('login')

        else:
            # ❌ Invalid or expired OTP
            messages.error(request, '❌ Invalid or expired OTP.')

    form = OTPVerificationForm()  # instantiate fresh form

    return render(request, 'registration/verify_otp.html', {
        'user': user,
        'form': form
    })


# -------------------- OTP PASSWORD RESET REQUEST --------------------
def otp_password_reset_request(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()
        if user:
            otp = str(random.randint(100000, 999999))
            EmailOTP.objects.create(user=user, otp_code=otp)
            send_mail(
                'AntsPro Password Reset OTP',
                f'Your OTP is {otp}',
                DEFAULT_FROM_EMAIL,
                [email]
            )
            request.session['reset_user_id'] = user.id
            return redirect('otp_password_verify')
        messages.error(request, 'No account found with this email')
    return render(request, 'registration/password_otp_request.html')


# -------------------- OTP PASSWORD VERIFY --------------------
def otp_password_verify(request):
    user_id = request.session.get('reset_user_id')
    user = User.objects.filter(id=user_id).first()

    if not user:
        messages.error(request, 'Session expired or invalid')
        return redirect('otp_password_reset_request')

    if request.method == 'POST':
        otp_input = request.POST.get('otp')
        otp_record = EmailOTP.objects.filter(user=user, otp_code=otp_input).last()

        if otp_record and otp_record.is_valid():
            return redirect('otp_password_reset')
        else:
            messages.error(request, 'Invalid or expired OTP')
    return render(request, 'registration/password_otp_verify.html')


# -------------------- OTP PASSWORD RESET --------------------
def otp_password_reset(request):
    user_id = request.session.get('reset_user_id')
    if not user_id:
        messages.error(request, 'Session expired. Please try again.')
        return redirect('reset-password')

    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        new_password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if new_password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('otp-password-reset')
        user.set_password(new_password)
        user.save()

        # 🔽 Log in the user after password reset
        login(request, user)

        # Clear session
        del request.session['reset_user_id']

        messages.success(request, 'Password reset successful. You are now logged in.')
        return redirect('dashboard')  # or 'home', 'profile', etc.

    return render(request, 'accounts/otp_password_reset.html')


class CustomPasswordResetView(PasswordResetView):
    template_name = 'registration/password_reset_form.html'
    email_template_name = 'registration/password_reset_email.html'
    subject_template_name = 'registration/password_reset_subject.txt'
