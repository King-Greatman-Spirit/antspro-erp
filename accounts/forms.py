from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, SetPasswordForm
from .models import User

# ------------------------------
# OTP Request Form
# ------------------------------
class OTPRequestForm(forms.Form):
    email = forms.EmailField()

    def __init__(self, *args, **kwargs):
        super(OTPRequestForm, self).__init__(*args, **kwargs)
        self.fields['email'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter your registered email'
        })

# ------------------------------
# OTP Verification Form
# ------------------------------
class OTPVerificationForm(forms.Form):
    otp = forms.CharField(label="Enter OTP", max_length=6)

    def __init__(self, *args, **kwargs):
        super(OTPVerificationForm, self).__init__(*args, **kwargs)
        self.fields['otp'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Enter 6-digit OTP'
        })

# ------------------------------
# New Password Form (For Reset)
# ------------------------------
class NewPasswordForm(SetPasswordForm):
    def __init__(self, *args, **kwargs):
        super(NewPasswordForm, self).__init__(*args, **kwargs)
        self.fields['new_password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'New Password'
        })
        self.fields['new_password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm New Password'
        })


# ------------------------------
# Custom User Registration Form
# ------------------------------
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = (
            'username', 'first_name', 'last_name', 'email', 'gender',
            'phone_number', 'password1', 'password2', 'role'
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Styling widgets
        for field_name in self.fields:
            field = self.fields[field_name]
            if field_name in ['role', 'gender']:
                field.widget.attrs.update({'class': 'form-select'})
            else:
                field.widget.attrs.update({'class': 'form-control'})

        self.fields['phone_number'].required = True
        self.fields['gender'].required = True


# ------------------------------
# Custom Login Form
# ------------------------------
class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(LoginForm, self).__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Username'
        })
        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Password'
        })
