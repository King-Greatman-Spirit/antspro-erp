import os
import django
from dotenv import load_dotenv
from django.contrib.auth import get_user_model

load_dotenv()
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'antspro.settings')
django.setup()

User = get_user_model()

username = os.getenv('DJANGO_SUPERUSER_USERNAME')
email = os.getenv('DJANGO_SUPERUSER_EMAIL')
password = os.getenv('DJANGO_SUPERUSER_PASSWORD')

if username and email and password:
    if not User.objects.filter(username=username).exists():
        print(f"Creating superuser: {username}")
        User.objects.create_superuser(username=username, email=email, password=password)
    else:
        print("Superuser already exists.")
else:
    print("Missing superuser environment variables.")
