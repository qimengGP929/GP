from django.db import models


class Department(models.Model):
    name = models.CharField("部门名称", max_length=80, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "部门"
        verbose_name_plural = "部门"

    def __str__(self):
        return self.name


class Employee(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", "在职"
        ON_LEAVE = "on_leave", "休假"
        DEPARTED = "departed", "离职"

    employee_no = models.CharField("工号", max_length=32, unique=True)
    full_name = models.CharField("姓名", max_length=80)
    department = models.ForeignKey(
        Department,
        verbose_name="部门",
        related_name="employees",
        on_delete=models.PROTECT,
    )
    position = models.CharField("职位", max_length=100)
    phone = models.CharField("联系电话", max_length=32, blank=True)
    work_email = models.EmailField("工作邮箱", blank=True)
    hire_date = models.DateField("入职日期")
    status = models.CharField(
        "任职状态",
        max_length=16,
        choices=Status.choices,
        default=Status.ACTIVE,
    )
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        ordering = ["employee_no"]
        verbose_name = "员工档案"
        verbose_name_plural = "员工档案"

    def __str__(self):
        return f"{self.employee_no} - {self.full_name}"
