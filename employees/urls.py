from django.urls import path

from . import views

app_name = "employees"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("employees/", views.EmployeeListView.as_view(), name="list"),
    path("employees/new/", views.EmployeeCreateView.as_view(), name="create"),
    path("employees/<int:pk>/edit/", views.EmployeeUpdateView.as_view(), name="edit"),
    path("employees/<int:pk>/delete/", views.EmployeeDeleteView.as_view(), name="delete"),
]
