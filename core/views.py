from django.shortcuts import render
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'core/home.html')

@login_required
def dashboard(request):
    user = request.user
    return render(request, 'core/dashboard.html', {
        'user': user,
        'role': getattr(user, 'role', 'N/A'),
    })
