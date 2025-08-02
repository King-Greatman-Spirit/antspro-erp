antspro/
│
├── accounts/                        # App for user auth and roles
│   ├── __init__.py
│   ├── admin.py                    # Registers CustomUser
│   ├── apps.py
│   ├── forms.py                    # User registration/login forms
│   ├── models.py                   # CustomUser (AbstractUser), Role
│   ├── views.py                    # Login, Logout, Register
│   ├── urls.py                     # /login/, /logout/, /register/
│   └── migrations/
│
├── employees/                      # App for HR and employee records
│   ├── __init__.py
│   ├── admin.py                    # Department, Position, Employee
│   ├── apps.py
│   ├── forms.py                    # EmployeeForm, DepartmentForm
│   ├── models.py                   # Employee, Department, Position
│   ├── views.py                    # List/Create/Detail/Edit
│   ├── urls.py                     # /employees/
│   └── migrations/
│
├── payroll/                        # App for salary, benefits, loans
│   ├── __init__.py
│   ├── admin.py                    # Salary, Loan, Payslip
│   ├── apps.py
│   ├── forms.py                    # LoanForm, PayslipForm
│   ├── models.py                   # Loan, Payslip, SalaryStructure
│   ├── views.py                    # Payroll dashboard, actions
│   ├── urls.py                     # /payroll/
│   └── migrations/
│
├── leave/                          # App for leave requests/approval
│   ├── __init__.py
│   ├── admin.py                    # LeaveType, LeaveRequest
│   ├── apps.py
│   ├── forms.py                    # LeaveRequestForm
│   ├── models.py                   # LeaveType, LeaveRequest
│   ├── views.py                    # Leave application, approvals
│   ├── urls.py                     # /leave/
│   └── migrations/
│
├── operations/                     # App for project & asset tracking
│   ├── __init__.py
│   ├── admin.py                    # Projects, Assets, Requests
│   ├── apps.py
│   ├── forms.py
│   ├── models.py                   # Project, Asset, Request
│   ├── views.py
│   ├── urls.py                     # /operations/
│   └── migrations/
│
├── helpcenter/                     # App for FAQs, tickets, support
│   ├── __init__.py
│   ├── admin.py                    # HelpTopic, Ticket
│   ├── apps.py
│   ├── forms.py                    # TicketForm
│   ├── models.py                   # HelpTopic, Ticket
│   ├── views.py                    # Help index, ticket submission
│   ├── urls.py                     # /helpcenter/
│   └── migrations/
│
├── core/                           # General utilities/dashboard
│   ├── __init__.py
│   ├── views.py                    # Dashboard, homepage
│   ├── urls.py
│
├── templates/
│   ├── base.html                   # Loads Bootstrap, navbar, footer
│   ├── includes/
│   │   ├── navbar.html
│   │   └── footer.html
│   ├── registration/
│   │   ├── login.html              # Login form
│   │   ├── register.html           # Registration form
│   │   └── logout.html             # Logged out message (optional)
│   ├── employees/
│   │   ├── employee_list.html
│   │   ├── employee_form.html
│   │   └── employee_detail.html
│   ├── core/
│   │   └── dashboard.html
│   ├── unauthorized.html
│
├── static/
│   ├── css/
│   │   └── style.css               # Custom CSS styles
│   ├── js/
│   │   └── main.js                # Optional: JS scripts
│   └── images/                    # Logos, avatars, UI icons
│
├── antspro/
│   ├── __init__.py
│   ├── settings.py                # All apps registered here
│   ├── urls.py                    # Root URL routing
│   ├── asgi.py
│   └── wsgi.py
│
├── db.sqlite3                     # SQLite for dev
├── manage.py                      # Django CLI
└── requirements.txt               # Python packages (pip freeze)
