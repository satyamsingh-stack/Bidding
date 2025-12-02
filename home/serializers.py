from rest_framework import serializers
from .models import *

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model=RoleModel
        fields='__all__'

class RegistrationSerializer(serializers.ModelSerializer):
    role=serializers.PrimaryKeyRelatedField(
        queryset=RoleModel.objects.all()
    )
    class Meta:
        model=UserModel
        fields=['username','companyName','email','password','role']
        extra_kwargs={'password':{'write_only':True}}

    def create(self,validated_data):
        user=UserModel.objects.create_user(**validated_data)
        return user
    
class LoginSerializers(serializers.ModelSerializer):
    email=serializers.EmailField(max_length=255)
    class Meta:
        model=UserModel
        fields=['email','password']

class AddBiddingSerializer(serializers.ModelSerializer):
    dateOfBidding = serializers.DateField(format="%d/%m/%Y", read_only=True)
    bidderId = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=BiddingModel
        fields = [
            'biddingId',
            'projectName',
            'bidAmount',
            'yearsToComplete',
            'dateOfBidding',
            'status',
            'bidderId'
        ]