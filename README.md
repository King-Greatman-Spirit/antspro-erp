# 🐜 AntsPro ERP

![License](https://img.shields.io/badge/license-MIT-green.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.3-blue?logo=bootstrap)
![Responsive](https://img.shields.io/badge/Responsive%20Design-Enabled-brightgreen)
![Status](https://img.shields.io/badge/Project%20Status-Active-success)

![GitHub Repo stars](https://img.shields.io/github/stars/King-Greatman-Spirit/antspro-erp?style=social)
![GitHub forks](https://img.shields.io/github/forks/King-Greatman-Spirit/antspro-erp?style=social)
![Repo Size](https://img.shields.io/github/repo-size/King-Greatman-Spirit/antspro-erp)

**AntsPro ERP — A Modular Enterprise Resource Planning (ERP) System for Oil & Gas, built with Django**

AntsPro ERP is a scalable, role-based management platform designed for organizations seeking robust HR, operations, inventory, payroll, and request tracking solutions — all in one professional package.

---

## 🚀 Project Overview

AntsPro is designed as a **modular ERP system** with:
✅ Clean architecture  
✅ Reusable Django apps  
✅ API-ready design  
✅ Comprehensive role-based access control

---

## 🛠️ Tech Stack

- **Backend:** Django + Django REST Framework
- **Frontend:** Django templates (Phase 1); future upgrades can use React/Vue
- **Database:** PostgreSQL
- **Deployment:** Docker, Gunicorn, Nginx on Linux servers
- **Authentication:** Custom User model
- **Email/Notifications:** Django email backends (SMTP/SES)

---

## 🧱 System Modules (Django Apps)

| Module          | Description                                         |
| --------------- | --------------------------------------------------- |
| `accounts`      | User authentication, roles, permissions             |
| `employees`     | Employee profiles, documents, next of kin           |
| `loans`         | Loan requests, approvals, repayments                |
| `leaves`        | Leave requests, approvals, calendar integration     |
| `payroll`       | Salary generation, payslips, tax calculations       |
| `inventory`     | Stock tracking, categories, audit                   |
| `operations`    | Work orders, project tasks                          |
| `requests`      | Internal service requests (e.g., IT, HR)            |
| `notifications` | Email and in-app alerts                             |
| `helpcenter`    | Knowledgebase, FAQs, support tickets                |
| `reporting`     | Charts, dashboards, PDF reports                     |
| `audit`         | Activity logs, system changes                       |
| `settings`      | Global ERP configurations                           |

---

## 👥 User Roles & Access Hierarchy

- **Staff**
- **Coordinator**
- **Supervisor**
- **Manager**
- **HR/Admin**

**Access Control:** Implemented with Django `Group`, `Permission`, and `CustomUser`. Decorators like `@role_required("manager")` enforce role-specific views.

---

## 🗂️ Database Schema & Key Tables

- **User (Custom):** username, email, password, role, is_active
- **Employee:** user (FK), department, position, profile_pic, date_joined
- **LeaveRequest:** employee (FK), type, start_date, end_date, status
- **Loan:** employee (FK), amount, tenure, repayment_schedule, status
- **Payroll:** employee (FK), base_salary, additions, deductions, total
- **InventoryItem:** name, category, quantity, reorder_level, status
- **Request:** raised_by, department, category, description, status, assigned_to
- **Ticket:** subject, message, raised_by, status, resolution_notes
- **Notification:** user (FK), message, type, seen, timestamp

A full **ERD diagram** will be generated during initial setup.

---

## 🎨 Wireframes & UI Layout

Key screens include:
- Login page
- Dashboard (role-specific views)
- Employee management
- Leave request forms
- Loan dashboards
- Inventory management
- Service request interfaces
- Notifications center
- Help Center knowledgebase

Basic **UI sketches/wireframes** will be provided before implementation.

---

## 📦 Project Structure

```
antspro/
├── accounts/
├── employees/
├── loans/
├── leaves/
├── payroll/
├── inventory/
├── requests/
├── notifications/
├── helpcenter/
├── audit/
├── templates/
├── static/
├── settings.py
```

---

## 🔌 API-Ready with DRF

Every module will expose clean, secure REST APIs for integration with mobile apps or third-party systems.

---

## 📨 Email & Notification System

- Email/in-app notifications triggered via Django signals.
- Support for SMTP or AWS SES for reliable delivery of system alerts.

---

## 🔒 Security Measures

- Role-based access control (middleware and decorators)
- Audit logs for all models (`created_by`, `modified_by`)
- Strong password policies, CSRF protection, HTTPS-only deployment

---

## 🚀 Deployment

- Dockerized deployment with PostgreSQL, Gunicorn, and Nginx
- Ready for VPS/cloud services (DigitalOcean, AWS, etc.)
- Static/media file management (local or cloud storage)

---

## ✅ Next Steps

We will:
1. Design the **ERD & Database Schema**
2. Create **Django Models** for each module
3. Prepare **UI Wireframes**
4. Build the **Django Project & App Structure**

---

## 🔗 Repository Setup

```bash
git remote add origin https://github.com/King-Greatman-Spirit/antspro-erp.git
git branch -M main
git push -u origin main
```

---

**License:** MIT  
**Author:** [King-Greatman-Spirit](https://github.com/King-Greatman-Spirit/)
```