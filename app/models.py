from django.db import models

class Booking(models.Model):
    CLASS_CHOICES = [
        ("silver", "Silver"),
        ("gold", "Gold"),
        ("platinum", "Platinum"),
    ]

    MEAL_CHOICES = [
        ("None", "None"),
        ("popcorn", "Pop Corn"),
        ("cold drink", "Cold Drink"),
        ("water bottle", "Water Bottle"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    person = models.PositiveIntegerField()
    class_category = models.CharField(max_length=20, choices=CLASS_CHOICES)
    meal = models.CharField(max_length=20, choices=MEAL_CHOICES, default="None")
    rate = models.PositiveIntegerField(default=0)
    price = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.class_category}"
