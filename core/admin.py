from django.contrib import admin

from .models import Equipment, Member, Staff, Payment


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ("full_name", "membership", "join_date", "contact", "is_active")
    search_fields = ("first_name", "last_name", "email", "contact")
    list_filter = ("membership", "time_slot", "gender")


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "contact", "city", "state")
    search_fields = ("first_name", "last_name", "email")


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("equipment_name", "muscles_used", "delivery_date", "cost")
    search_fields = ("equipment_name", "muscles_used")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("member", "amount", "payment_date", "payment_method")
    search_fields = ("member__first_name", "member__last_name", "member__contact")
    list_filter = ("payment_method", "payment_date")