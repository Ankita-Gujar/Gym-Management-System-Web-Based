from datetime import date

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Equipment, Member, Staff, Payment


class DateInput(forms.DateInput):
    input_type = "date"

    def __init__(self, **kwargs):
        kwargs.setdefault("format", "%Y-%m-%d")
        super().__init__(**kwargs)


class PersonFormMixin:
    """Shared validation for Member and Staff forms."""

    def clean_dob(self):
        dob = self.cleaned_data["dob"]
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if dob >= today:
            raise forms.ValidationError("Date of birth cannot be in the future.")
        if age < 14:
            raise forms.ValidationError("Must be at least 14 years old.")
        return dob

    def clean_first_name(self):
        return self.cleaned_data["first_name"].strip().title()

    def clean_last_name(self):
        return self.cleaned_data["last_name"].strip().title()


class MemberForm(PersonFormMixin, forms.ModelForm):
    class Meta:
        model = Member
        fields = ["first_name", "last_name", "gender", "dob", "email", "contact",
                  "join_date", "time_slot", "membership", "address"]
        widgets = {
            "dob": DateInput(),
            "join_date": DateInput(),
            "address": forms.Textarea(attrs={"rows": 3}),
        }


class StaffForm(PersonFormMixin, forms.ModelForm):
    class Meta:
        model = Staff
        fields = ["first_name", "last_name", "gender", "dob", "email", "contact",
                  "join_date", "state", "city"]
        widgets = {"dob": DateInput(), "join_date": DateInput()}


class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ["equipment_name", "description", "muscles_used", "delivery_date", "cost"]
        widgets = {
            "delivery_date": DateInput(),
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_cost(self):
        cost = self.cleaned_data["cost"]
        if cost <= 0:
            raise forms.ValidationError("Cost must be greater than zero.")
        return cost


class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ["member", "amount", "payment_date", "payment_method", "notes"]
        widgets = {
            "payment_date": DateInput(),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }

    def clean_amount(self):
        amount = self.cleaned_data["amount"]
        if amount <= 0:
            raise forms.ValidationError("Payment amount must be greater than zero.")
        return amount


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class ForgotPasswordForm(forms.Form):
    """Simple reset for a college project: username + email must match."""
    username = forms.CharField()
    email = forms.EmailField()
    new_password = forms.CharField(widget=forms.PasswordInput, min_length=6)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean(self):
        data = super().clean()
        if data.get("new_password") != data.get("confirm_password"):
            raise forms.ValidationError("Passwords do not match.")
        user = User.objects.filter(username=data.get("username"),
                                   email__iexact=data.get("email", "")).first()
        if not user:
            raise forms.ValidationError("No account matches that username and email.")
        data["user"] = user
        return data