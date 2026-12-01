from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from core.models import Equipment, Member, Staff


class Command(BaseCommand):
    help = "Create an admin login and some demo data"

    def handle(self, *args, **options):
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@gym.com", "admin123")
            self.stdout.write("Created user admin / admin123")

        today = date.today()
        demo = [
            ("Rohan", "Patil", "Male", "Monthly", 5, "Morning"),
            ("Sneha", "Kulkarni", "Female", "Quarterly", 85, "Evening"),
            ("Aman", "Shaikh", "Male", "Yearly", 10, "Afternoon"),
            ("Priya", "Deshmukh", "Female", "Monthly", 45, "Morning"),
            ("Vikas", "Jadhav", "Male", "Monthly", 25, "Evening"),
        ]
        for i, (f, l, g, plan, ago, slot) in enumerate(demo):
            Member.objects.get_or_create(
                email=f"{f.lower()}@example.com",
                defaults=dict(first_name=f, last_name=l, gender=g, dob=date(2000, 1, 1 + i),
                              contact=f"98765432{i:02d}", join_date=today - timedelta(days=ago),
                              time_slot=slot, membership=plan, address="Pune, Maharashtra"))

        Staff.objects.get_or_create(
            email="trainer@example.com",
            defaults=dict(first_name="Suresh", last_name="More", gender="Male",
                          dob=date(1992, 5, 14), contact="9123456780", state="Maharashtra", city="Pune"))

        for name, desc, muscles, cost in [
            ("Treadmill", "Motorised cardio machine", "Legs, Heart", "85000"),
            ("Bench Press", "Flat barbell bench", "Chest, Triceps", "22000"),
            ("Lat Pulldown", "Cable back machine", "Back, Biceps", "35000"),
        ]:
            Equipment.objects.get_or_create(
                equipment_name=name,
                defaults=dict(description=desc, muscles_used=muscles,
                              delivery_date=today - timedelta(days=200), cost=Decimal(cost)))
        self.stdout.write(self.style.SUCCESS("Demo data ready."))
