from rest_framework import serializers

from .models import Payment, User


class PaymentUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id", "email", "first_name", "last_name")


class PaymentSerializer(serializers.ModelSerializer):
    user = PaymentUserSerializer(read_only=True)

    class Meta:
        model = Payment
        fields = "__all__"
