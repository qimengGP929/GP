from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from .models import Department, Employee


class EmployeeAccessTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.department = Department.objects.create(name="产品部")
        cls.employee = Employee.objects.create(
            employee_no="E001",
            full_name="林晓",
            department=cls.department,
            position="产品经理",
            hire_date="2024-01-15",
        )
        user_model = get_user_model()
        cls.reader = user_model.objects.create_user(username="reader")
        cls.reader.groups.add(Group.objects.get(name="HR只读"))
        cls.manager = user_model.objects.create_user(username="manager")
        cls.manager.groups.add(Group.objects.get(name="HR管理员"))

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse("employees:list"))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('employees:list')}",
        )

    def test_read_only_user_can_search_but_cannot_create(self):
        self.client.force_login(self.reader)

        response = self.client.get(reverse("employees:list"), {"q": "林晓"})
        self.assertContains(response, "林晓")
        self.assertEqual(
            self.client.get(reverse("employees:create")).status_code,
            403,
        )

    def test_dashboard_requires_view_permission_and_renders_for_reader(self):
        self.client.force_login(self.reader)

        response = self.client.get(reverse("employees:dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "员工概览")
        self.assertContains(response, "林晓")

    def test_manager_can_create_and_update_employee(self):
        self.client.force_login(self.manager)
        create_response = self.client.post(
            reverse("employees:create"),
            {
                "employee_no": "E002",
                "full_name": "陈宁",
                "department": self.department.pk,
                "position": "设计师",
                "phone": "",
                "work_email": "",
                "hire_date": "2025-03-10",
                "status": Employee.Status.ACTIVE,
            },
        )

        self.assertRedirects(create_response, reverse("employees:list"))
        employee = Employee.objects.get(employee_no="E002")
        update_response = self.client.post(
            reverse("employees:edit", args=[employee.pk]),
            {
                "employee_no": "E002",
                "full_name": "陈宁",
                "department": self.department.pk,
                "position": "高级设计师",
                "phone": "",
                "work_email": "",
                "hire_date": "2025-03-10",
                "status": Employee.Status.ACTIVE,
            },
        )

        self.assertRedirects(update_response, reverse("employees:list"))
        employee.refresh_from_db()
        self.assertEqual(employee.position, "高级设计师")

    def test_duplicate_employee_number_is_rejected(self):
        self.client.force_login(self.manager)
        response = self.client.post(
            reverse("employees:create"),
            {
                "employee_no": "E001",
                "full_name": "重复工号",
                "department": self.department.pk,
                "position": "测试",
                "hire_date": "2025-03-10",
                "status": Employee.Status.ACTIVE,
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context["form"].errors["employee_no"])
