from django.db import models

# ------------------------------
# EMPLOYEES: Employee Profile
# ------------------------------
class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Position(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title

# models.py
class Employee(models.Model):
    user = models.OneToOneField('accounts.User', on_delete=models.CASCADE)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    position = models.ForeignKey(Position, on_delete=models.SET_NULL, null=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', null=True, blank=True)
    date_joined = models.DateField(auto_now_add=True)
    phone = models.CharField(max_length=15, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    @property
    def full_name(self):
        return self.user.get_full_name()

    @property
    def email(self):
        return self.user.email

    @property
    def date_hired(self):
        return self.date_joined

    def __str__(self):
        return f"{self.full_name} ({self.position})"
