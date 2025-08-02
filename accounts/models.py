from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
import random
from datetime import timedelta
from django.utils import timezone

# ------------------------------
# ACCOUNTS: Custom User Model
# ------------------------------
class User(AbstractUser):
    class Role(models.TextChoices):
        STAFF = 'staff', _('Staff')
        COORDINATOR = 'coordinator', _('Coordinator')
        SUPERVISOR = 'supervisor', _('Supervisor')
        MANAGER = 'manager', _('Manager')
        HR = 'hr', _('HR/Admin')

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STAFF
    )
    gender = models.CharField(
        max_length=10, 
        choices=[('Male', 'Male'), ('Female', 'Female')], 
        blank=True, 
        null=True
    )
    phone_number = models.CharField(
        max_length=15, 
        blank=True, 
        null=True
    )

    def __str__(self):
        return f"{self.username} ({self.role})"

# ------------------------------
# ACCOUNTS: Email OTP Model
# ------------------------------
class EmailOTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # allow multiple OTPs
    otp_code = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_valid(self):
        expiry_time = self.created_at + timedelta(minutes=10)
        return timezone.now() <= expiry_time
