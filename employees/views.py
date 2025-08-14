# employees/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Employee
from .forms import EmployeeForm
from accounts.models import User

# Flexible role-based check
def role_required(*roles):
    def decorator(view_func):
        def _wrapped_view(request, *args, **kwargs):
            if hasattr(request.user, 'role') and request.user.role in roles:
                return view_func(request, *args, **kwargs)
            return render(request, 'unauthorized.html', status=403)
        return _wrapped_view
    return decorator

@login_required
# @role_required('hr', 'manager', 'supervisor')
def employee_list(request):
    employees = Employee.objects.select_related('user', 'department', 'position').all()
    return render(request, 'employees/employee_list.html', {'employees': employees})

@login_required
# @role_required('hr')
def employee_create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form})

@login_required
# @role_required('hr', 'manager', 'supervisor')
def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employees/employee_detail.html', {'employee': employee})

@login_required
def hr_dashboard(request):
    # employees = User.objects.filter(role=User.Role.STAFF).order_by('id')
    employees = User.objects.all().order_by('id')  # Fetch everyone
    return render(request, 'hr/dashboard.html', {'employees': employees})


