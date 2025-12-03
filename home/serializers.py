from rest_framework import serializers
from .models import *

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model=RoleModel
        fields='__all__'

class RegistrationsSerializer(serializers.ModelSerializer):
    role=serializers.PrimaryKeyRelatedField(
        queryset=RoleModel.objects.all()
    )
    class Meta:
        model=UserModel
        fields=['userName','companyName','email','password','role']
        extra_kwargs={"password":{'write_only':True}}

    def create(self,validated_data):
        user=UserModel.objects.create_user(**validated_data)
        return user

class LoginSerializer(serializers.ModelSerializer):
    email=serializers.EmailField()
    class Meta:
        model=UserModel
        fields=['email','password']

class BiddingSerializer(serializers.ModelSerializer):
    dateOfBidding=serializers.DateField(format='%d/%m/%y',read_only=True)
    bidderId=serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=BiddingModel
        fields=[
            'id',
            'biddingId',
            'projectName',
            'bidAmount',
            'yearsToComplete',
            'dateOfBidding',
            'status',
            'bidderId'
        ]