# forms.py
from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    full_name = forms.CharField(disabled=True, required=False, label='Full Name')
    email = forms.EmailField(disabled=True, required=False, label='Email')
    date_hired = forms.DateField(disabled=True, required=False, label='Date Hired')

    class Meta:
        model = Employee
        fields = ['user', 'full_name', 'email', 'date_hired', 'department', 'position', 'profile_pic', 'phone', 'address']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['full_name'].initial = self.instance.user.get_full_name()
            self.fields['email'].initial = self.instance.user.email
            self.fields['date_hired'].initial = self.instance.date_joined
