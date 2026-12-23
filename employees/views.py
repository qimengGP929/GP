from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.views import redirect_to_login
from django.db.models import Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import EmployeeForm
from .models import Department, Employee


class EmployeePermissionMixin(LoginRequiredMixin, PermissionRequiredMixin):
    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            return super().handle_no_permission()
        return redirect_to_login(
            self.request.get_full_path(),
            self.get_login_url(),
            self.get_redirect_field_name(),
        )


@login_required
@permission_required("employees.view_employee", raise_exception=True)
def dashboard(request):
    context = {
        "employee_count": Employee.objects.count(),
        "active_count": Employee.objects.filter(status=Employee.Status.ACTIVE).count(),
        "department_count": Department.objects.count(),
        "recent_employees": Employee.objects.select_related("department")[:5],
    }
    return render(request, "employees/dashboard.html", context)


class EmployeeListView(EmployeePermissionMixin, ListView):
    model = Employee
    permission_required = "employees.view_employee"
    raise_exception = True
    template_name = "employees/employee_list.html"
    context_object_name = "employees"
    paginate_by = 15

    def get_queryset(self):
        queryset = Employee.objects.select_related("department")
        query = self.request.GET.get("q", "").strip()
        department_id = self.request.GET.get("department", "")
        status = self.request.GET.get("status", "")

        if query:
            queryset = queryset.filter(
                Q(employee_no__icontains=query)
                | Q(full_name__icontains=query)
                | Q(position__icontains=query)
                | Q(department__name__icontains=query)
            )
        department_ids = {
            str(pk) for pk in Department.objects.values_list("pk", flat=True)
        }
        if department_id in department_ids:
            queryset = queryset.filter(department_id=department_id)
        if status in Employee.Status.values:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(
            q=self.request.GET.get("q", "").strip(),
            selected_department=self.request.GET.get("department", ""),
            selected_status=self.request.GET.get("status", ""),
            departments=Department.objects.all(),
            statuses=Employee.Status.choices,
        )
        return context


class EmployeeCreateView(EmployeePermissionMixin, CreateView):
    model = Employee
    form_class = EmployeeForm
    permission_required = "employees.add_employee"
    raise_exception = True
    template_name = "employees/employee_form.html"
    success_url = reverse_lazy("employees:list")

    def form_valid(self, form):
        messages.success(self.request, "员工档案已创建。")
        return super().form_valid(form)


class EmployeeUpdateView(EmployeePermissionMixin, UpdateView):
    model = Employee
    form_class = EmployeeForm
    permission_required = "employees.change_employee"
    raise_exception = True
    template_name = "employees/employee_form.html"
    success_url = reverse_lazy("employees:list")

    def form_valid(self, form):
        messages.success(self.request, "员工档案已更新。")
        return super().form_valid(form)


class EmployeeDeleteView(EmployeePermissionMixin, DeleteView):
    model = Employee
    permission_required = "employees.delete_employee"
    raise_exception = True
    template_name = "employees/employee_confirm_delete.html"
    success_url = reverse_lazy("employees:list")

    def form_valid(self, form):
        messages.success(self.request, "员工档案已删除。")
        return super().form_valid(form)
