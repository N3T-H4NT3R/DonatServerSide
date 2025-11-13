from .models import Donation, Patient, Patient_Account
from rest_framework import serializers



class Patient_Serializer(serializers.ModelSerializer):
    class Meta:
        fields = "__all__"
        model = Patient

class Patient_Account_Serializer(serializers.ModelSerializer):
    class Meta:
        fields = ["name", "number", "account_name"]
        model = Patient_Account

class Fetch_Donated_Serializer(serializers.ModelSerializer):
    class Meta:
        fields = "__all__"
        model = Donation

class Change_Donation_Serializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    is_public = serializers.BooleanField()
    is_verified = serializers.BooleanField()

    class Meta:
        fields = ["id", "is_verified", "is_public"]


class Recored_Donation_Serializer(serializers.Serializer):
    full_name = serializers.CharField(max_length=50)
    email_address = serializers.EmailField(max_length=50, required=False)
    amount = serializers.DecimalField(default=0, max_digits=10, decimal_places=2)
    screenshot = serializers.ImageField()
    hear_from = serializers.CharField(max_length=50, required=False)

    class Meta:
        fields = ["full_name", "email_address", "amount", "screenshot", "donated_date"]

    def validate(self, attrs):
        amount = attrs.get("amount")
        fname = attrs.get("full_name")
        email = attrs.get("email_address")
        screenshot = attrs.get("screenshot")

        if not amount:
            raise serializers.ValidationError({"amount": "Amount is required!"})

        if not fname:
            raise serializers.ValidationError({"full_name": "Full Name is required!"})

        if not screenshot:
            raise serializers.ValidationError({"screenshot": "Transfer Screenshot is required!"})
        
        return attrs
    
    def create(self, validated_data):
        return Donation.objects.create(**validated_data)