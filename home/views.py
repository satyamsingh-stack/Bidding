from django.shortcuts import render
from .models import *
from .serializers import *
from .permissions import *
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.permissions import IsAuthenticated

def helper(user):
    refresh=RefreshToken.for_user(user)
    return str(refresh.access_token)

class RoleView(APIView):
    def post(self,request):
        serializer=RoleSerializer(data=request.data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class RegistrationView(APIView):
    def post(self,request):
        serializer=RegistrationsSerializer(data=request.data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class LoginView(APIView):
    def post(self,request):
        serializer=LoginSerializer(data=request.data)
        if(serializer.is_valid()):
            email=serializer.validated_data.get('email')
            password=serializer.validated_data.get('password')
            user=authenticate(email=email,password=password)
            if(user is not None):
                token=helper(user)
                return Response({"JWT":token,"status":"200"},status=status.HTTP_200_OK)
            return Response({"Message":"Invalid credentials"},status=status.HTTP_400_BAD_REQUEST)
        return Response(serializers.errors,status=status.HTPP_400_BAD_REQUEST)

class AddBiddingView(APIView):
    permission_classes=[IsAuthenticated,IsBidder]
    def post(self,request):
        serializer=BiddingSerializer(data=request.data)
        if(serializer.is_valid()):
            serializer.save(bidderId=request.user)
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class ListBiddingParam(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        bidAmount=request.query_params.get('bidAmount')
        if(bidAmount is not None):
            bidding=BiddingModel.objects.filter(bidAmount__gt=bidAmount)
            serializer=BiddingSerializer(bidding,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response({"Message":"Incorrect url"},status=status.HTTP_404_NOT_FOUND)
    
class UpdateStatusView(APIView):
    permission_classes=[IsAuthenticated,IsApprover]
    def patch(self,request,id):
        try:
            bidding=BiddingModel.objects.get(id=id)
        except BiddingModel.DoesNotExist:
            return Response({"Model not found"},status=status.HTTP_404_NOT_FOUND)
        serializer=BiddingSerializer(bidding,data=request.data,partial=True)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class deleteOpView(APIView):
    permission_classes=[IsAuthenticated]
    def delete(self,request,id):
        try:
            bidding=BiddingModel.objects.get(id=id)
        except BiddingModel.DoesNotExist:
            return Response({"message":"not found"},status=status.HTTP_404_NOT_FOUND)
        user=request.user
        if(user.role.roleName=="APPROVER" or user==bidding.bidderId):
            bidding.delete()
            return Response({"deleted sucessfully"},status=status.HTTP_200_OK)
        return Response({"message":"you are not allowed to delete it"},status=status.HTTP_400_BAD_REQUEST)
    
class TestinView(APIView):
    def get(self,request):
        bidding=BiddingModel.objects.all()
        serializer=BiddingSerializer(bidding,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)