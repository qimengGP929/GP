from django.contrib import admin

from .models import Department, Employee


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    search_fields = ["name"]


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = [
        "employee_no",
        "full_name",
        "department",
        "position",
        "hire_date",
        "status",
    ]
    list_filter = ["department", "status"]
    search_fields = ["employee_no", "full_name", "position", "work_email"]
