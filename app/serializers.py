from rest_framework import serializers
from .models import Booking

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = [
            "id",
            "name",
            "email",
            "contact",
            "person",
            "class_category",
            "meal",
            "rate",
            "price",
            "created_at"
        ]
