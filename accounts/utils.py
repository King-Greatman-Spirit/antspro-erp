from .models import EmailOTP
import random

def generate_and_send_otp(user):
    otp = f"{random.randint(100000, 999999)}"

    # Remove previous OTPs (optional but recommended)
    EmailOTP.objects.filter(user=user).delete()

    # Save new OTP
    EmailOTP.objects.create(user=user, otp_code=otp)

    # Send email (basic example)
    user.email_user(
        subject="Your OTP Code",
        message=f"Your OTP code is: {otp}",
    )
