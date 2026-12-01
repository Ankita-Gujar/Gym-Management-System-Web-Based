from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import (EquipmentForm, ForgotPasswordForm, MemberForm, SignupForm,
                    StaffForm, PaymentForm)
from .models import PLAN_DAYS, Equipment, Member, Staff, Payment


# ---------------------------------------------------------------- auth
def signup(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Account created. Welcome!")
        return redirect("dashboard")
    return render(request, "core/signup.html", {"form": form})


def forgot_password(request):
    form = ForgotPasswordForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.cleaned_data["user"]
        user.set_password(form.cleaned_data["new_password"])
        user.save()
        messages.success(request, "Password updated. Please log in.")
        return redirect("login")
    return render(request, "core/forgot_password.html", {"form": form})


# ----------------------------------------------------------- dashboard
def _active_q(today):
    q = Q()
    for plan, days in PLAN_DAYS.items():
        q |= Q(membership=plan, join_date__gte=today - timedelta(days=days))
    return q


def _expiring_q(today):
    q = Q()
    for plan, days in PLAN_DAYS.items():
        q |= Q(membership=plan,
               join_date__gte=today - timedelta(days=days),
               join_date__lte=today - timedelta(days=days - 7))
    return q


@login_required
def dashboard(request):
    today = timezone.localdate()
    members = Member.objects.all()
    active = members.filter(_active_q(today)).count()
    total = members.count()
    context = {
        "total": total,
        "active": active,
        "inactive": total - active,
        "expiring": members.filter(_expiring_q(today)).count(),
        "joined_today": members.filter(join_date=today).count(),
        "staff_count": Staff.objects.count(),
        "equipment_count": Equipment.objects.count(),
        "equipment_cost": Equipment.objects.aggregate(s=Sum("cost"))["s"] or 0,
        "total_revenue": Payment.objects.aggregate(s=Sum("amount"))["s"] or 0,
        "recent_members": members[:5],
        "plan_counts": [(p, members.filter(membership=p).count()) for p in PLAN_DAYS],
    }
    return render(request, "core/dashboard.html", context)


# ------------------------------------------------------------- members
@login_required
def member_list(request):
    q = request.GET.get("q", "").strip()
    members = Member.objects.all()
    if q:
        members = members.filter(
            Q(first_name__icontains=q) | Q(last_name__icontains=q) |
            Q(email__icontains=q) | Q(contact__icontains=q))
    return render(request, "core/member_list.html", {"members": members, "q": q})


@login_required
def member_add(request):
    form = MemberForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        member = form.save()
        messages.success(request, f"{member.full_name} added successfully.")
        return redirect("member_list")
    return render(request, "core/form.html",
                  {"form": form, "title": "Add New Member", "cancel_url": "member_list"})


@login_required
def member_edit(request, pk):
    member = get_object_or_404(Member, pk=pk)
    form = MemberForm(request.POST or None, instance=member)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Member updated.")
        return redirect("member_list")
    return render(request, "core/form.html",
                  {"form": form, "title": f"Edit {member.full_name}", "cancel_url": "member_list"})


@login_required
def member_delete(request, pk):
    member = get_object_or_404(Member, pk=pk)
    if request.method == "POST":
        member.delete()
        messages.success(request, "Member deleted.")
        return redirect("member_list")
    return render(request, "core/confirm_delete.html",
                  {"object": member, "kind": "member", "cancel_url": "member_list"})


# --------------------------------------------------------------- staff
@login_required
def staff_list(request):
    return render(request, "core/staff_list.html", {"staff": Staff.objects.all()})


@login_required
def staff_add(request):
    form = StaffForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        s = form.save()
        messages.success(request, f"{s.full_name} added to staff.")
        return redirect("staff_list")
    return render(request, "core/form.html",
                  {"form": form, "title": "Add New Staff", "cancel_url": "staff_list"})


@login_required
def staff_delete(request, pk):
    obj = get_object_or_404(Staff, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Staff member deleted.")
        return redirect("staff_list")
    return render(request, "core/confirm_delete.html",
                  {"object": obj, "kind": "staff member", "cancel_url": "staff_list"})


# ----------------------------------------------------------- equipment
@login_required
def equipment_list(request):
    return render(request, "core/equipment_list.html", {"items": Equipment.objects.all()})


@login_required
def equipment_add(request):
    form = EquipmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        e = form.save()
        messages.success(request, f"{e.equipment_name} added.")
        return redirect("equipment_list")
    return render(request, "core/form.html",
                  {"form": form, "title": "Add Equipment", "cancel_url": "equipment_list"})


@login_required
def equipment_delete(request, pk):
    obj = get_object_or_404(Equipment, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Equipment deleted.")
        return redirect("equipment_list")
    return render(request, "core/confirm_delete.html",
                  {"object": obj, "kind": "equipment", "cancel_url": "equipment_list"})


# ------------------------------------------------------------- payments
@login_required
def payment_list(request):
    payments = Payment.objects.all()
    total_revenue = payments.aggregate(s=Sum("amount"))["s"] or 0
    return render(request, "core/payment_list.html", {"payments": payments, "total_revenue": total_revenue})


@login_required
def payment_add(request):
    form = PaymentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        p = form.save()
        messages.success(request, f"Payment of ₹{p.amount} recorded successfully.")
        return redirect("payment_list")
    return render(request, "core/form.html",
                  {"form": form, "title": "Record New Payment", "cancel_url": "payment_list"})


@login_required
def payment_delete(request, pk):
    obj = get_object_or_404(Payment, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Payment record deleted.")
        return redirect("payment_list")
    return render(request, "core/confirm_delete.html",
                  {"object": obj, "kind": "payment record", "cancel_url": "payment_list"})