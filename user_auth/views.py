from decimal import Decimal
from rest_framework import status
from .custemers import Send_Second_Message
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import IsAdminUser
from .models import Patient, Patient_Account, Donation
from .serializers import (
    Patient_Serializer,
    Patient_Account_Serializer,
    Fetch_Donated_Serializer,
    Recored_Donation_Serializer,
    Change_Donation_Serializer
    )


#Fetch Patient Information
class Patient_Viwe(GenericAPIView):
    serializer_class = Patient_Serializer
    queryset = Patient.objects.all()

    def get(self, request):
        patient = self.get_queryset()
        serialized = self.serializer_class(patient, many=True)

        return Response(serialized.data, status=status.HTTP_200_OK)

#Fetch Patient Account Number
class Patient_Account_Viwe(GenericAPIView):
    serializer_class = Patient_Account_Serializer
    queryset = Patient_Account.objects.all()

    def get(self, request):
        patient = self.get_queryset()
        serialized = self.serializer_class(patient, many=True)

        return Response(serialized.data, status=status.HTTP_200_OK)

#Fetch Donated Data
class Fetch_Donated_View(GenericAPIView):
    serializer_class = Fetch_Donated_Serializer
    queryset = Donation.objects.all()

    def get(self, request):
        patient = self.get_queryset()
        serialized = self.serializer_class(patient, many=True)

        return Response(serialized.data, status=status.HTTP_200_OK)


#Change Donated Data
class Update_Donated_View(GenericAPIView):
    serializer_class = Change_Donation_Serializer

    def put(self, request, id):
        donation = get_object_or_404(Donation, id=id)
        donation.is_public = True
        donation.save()

        return Response({
            "msg": f"Donation {donation.amount} is now Public",
        }, status=status.HTTP_200_OK)

#Verify Donated
class Verify_Donated_View(GenericAPIView):
    serializer_class = Change_Donation_Serializer
    permission_classes = [IsAdminUser]

    def put(self, request, id):
        donation = get_object_or_404(Donation, id=id)
        donation.is_verified = True
        donation.save()

        email = donation.email_address
        patient = Patient.objects.first()
        donated_amount = donation.amount
        if donation.is_verified:
            patient.current_amount += Decimal(donated_amount)
            patient.save()

        if email:
            Send_Second_Message(email)

        return Response({
            "msg": f"Donation {donation.amount} is now Verified"
        }, status=status.HTTP_200_OK)


#Recored Donated Data
class Recored_Donation_View(GenericAPIView):
    serializer_class=Recored_Donation_Serializer

    def post(self, request):
        serialized = self.serializer_class(data=request.data)
        if serialized.is_valid(raise_exception=True):
            serialized.save()
            donated_amount = serialized.data.get("amount")

            return Response({
                "msg": f"Thank You for donation of {donated_amount} Birr",
                "data": serialized.data
            }, status=status.HTTP_200_OK)
        
        return Response(status=status.HTTP_402_PAYMENT_REQUIRED)