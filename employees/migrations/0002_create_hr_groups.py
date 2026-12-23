from django.conf import settings
from django.db import migrations


def create_hr_groups(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")
    Employee = apps.get_model("employees", "Employee")
    content_type = ContentType.objects.get_for_model(Employee)

    permissions = {}
    for action, label in [
        ("add", "add"),
        ("change", "change"),
        ("delete", "delete"),
        ("view", "view"),
    ]:
        codename = f"{action}_employee"
        permissions[codename], _ = Permission.objects.get_or_create(
            codename=codename,
            content_type=content_type,
            defaults={"name": f"Can {label} employee"},
        )

    manager_group, _ = Group.objects.get_or_create(name="HR管理员")
    manager_group.permissions.add(*permissions.values())

    reader_group, _ = Group.objects.get_or_create(name="HR只读")
    reader_group.permissions.add(permissions["view_employee"])


class Migration(migrations.Migration):
    dependencies = [
        ("employees", "0001_initial"),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(create_hr_groups, migrations.RunPython.noop),
    ]
