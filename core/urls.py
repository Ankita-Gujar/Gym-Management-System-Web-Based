from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    # Authentication
    path("login/", auth_views.LoginView.as_view(template_name="core/login.html",
                                                redirect_authenticated_user=True), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("signup/", views.signup, name="signup"),
    path("forgot-password/", views.forgot_password, name="forgot_password"),

    # Dashboard
    path("", views.dashboard, name="dashboard"),

    # Members
    path("members/", views.member_list, name="member_list"),
    path("members/add/", views.member_add, name="member_add"),
    path("members/<int:pk>/edit/", views.member_edit, name="member_edit"),
    path("members/<int:pk>/delete/", views.member_delete, name="member_delete"),

    # Staff
    path("staff/", views.staff_list, name="staff_list"),
    path("staff/add/", views.staff_add, name="staff_add"),
    path("staff/<int:pk>/delete/", views.staff_delete, name="staff_delete"),

    # Equipment
    path("equipment/", views.equipment_list, name="equipment_list"),
    path("equipment/add/", views.equipment_add, name="equipment_add"),
    path("equipment/<int:pk>/delete/", views.equipment_delete, name="equipment_delete"),

    # Payments & Billing
    path("payments/", views.payment_list, name="payment_list"),
    path("payments/add/", views.payment_add, name="payment_add"),
    path("payments/<int:pk>/delete/", views.payment_delete, name="payment_delete"),
]