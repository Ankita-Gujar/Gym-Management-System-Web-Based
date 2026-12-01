from datetime import timedelta

from django.core.validators import RegexValidator
from django.db import models
from django.utils import timezone

# Membership plan -> number of days it stays valid
PLAN_DAYS = {"Monthly": 30, "Quarterly": 90, "Yearly": 365}

phone_validator = RegexValidator(r"^\d{10}$", "Contact number must be exactly 10 digits.")

GENDER_CHOICES = [("Male", "Male"), ("Female", "Female"), ("Other", "Other")]


class Member(models.Model):
    PLAN_CHOICES = [(p, p) for p in PLAN_DAYS]
    SLOT_CHOICES = [
        ("Morning", "Morning (6 AM - 10 AM)"),
        ("Afternoon", "Afternoon (12 PM - 4 PM)"),
        ("Evening", "Evening (5 PM - 9 PM)"),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    dob = models.DateField("Date of birth")
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=10, validators=[phone_validator])
    join_date = models.DateField(default=timezone.localdate)
    time_slot = models.CharField("Preferred time", max_length=10, choices=SLOT_CHOICES)
    membership = models.CharField(max_length=10, choices=PLAN_CHOICES)
    address = models.TextField()

    class Meta:
        ordering = ["-join_date", "first_name"]

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def expiry_date(self):
        return self.join_date + timedelta(days=PLAN_DAYS[self.membership])

    @property
    def days_left(self):
        return (self.expiry_date - timezone.localdate()).days

    @property
    def is_active(self):
        return self.days_left >= 0

    @property
    def expiring_soon(self):
        return 0 <= self.days_left <= 7


class Staff(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    dob = models.DateField("Date of birth")
    email = models.EmailField(unique=True)
    contact = models.CharField(max_length=10, validators=[phone_validator])
    join_date = models.DateField(default=timezone.localdate)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)

    class Meta:
        ordering = ["first_name"]
        verbose_name_plural = "staff"

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Equipment(models.Model):
    equipment_name = models.CharField(max_length=100)
    description = models.TextField()
    muscles_used = models.CharField(max_length=150)
    delivery_date = models.DateField()
    cost = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        ordering = ["equipment_name"]
        verbose_name_plural = "equipment"

    def __str__(self):
        return self.equipment_name

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('Cash', 'Cash'),
        ('UPI', 'UPI / Online'),
        ('Card', 'Credit/Debit Card'),
    ]

    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    payment_date = models.DateField(default=timezone.localdate)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_METHODS, default='Cash')
    notes = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-payment_date']

    def __str__(self):
        return f"{self.member.full_name} - ₹{self.amount} ({self.payment_date})"