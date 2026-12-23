from django import forms

from .models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = [
            "employee_no",
            "full_name",
            "department",
            "position",
            "phone",
            "work_email",
            "hire_date",
            "status",
        ]
        widgets = {
            "employee_no": forms.TextInput(attrs={"autocomplete": "off"}),
            "full_name": forms.TextInput(attrs={"autocomplete": "name"}),
            "phone": forms.TextInput(attrs={"autocomplete": "tel"}),
            "work_email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "hire_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["department"].empty_label = "请选择部门"
        self.fields["hire_date"].input_formats = ["%Y-%m-%d"]
