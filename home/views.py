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

# Create your views here.

def helper(user):
    refresh=RefreshToken.for_user(user)
    return str(refresh.access_token)

class AddingRoleView(APIView):
    def post(self,request):
        serializer=RoleSerializer(data=request.data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class RegistrationView(APIView):
    def post(self,request):
        serializer=RegistrationSerializer(data=request.data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class LoginView(APIView):
    def post(self,request):
        serializer=LoginSerializers(data=request.data)
        if(serializer.is_valid()):
            email=serializer.validated_data.get('email')
            password=serializer.validated_data.get('password')
            user=authenticate(email=email,password=password)
            if(user is not None):
                token=helper(user)
                return Response({'JWT':token,'status':'200'},status=status.HTTP_200_OK)
            return Response('Invalid Credentials',status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class AddingBidder(APIView):
    permission_classes = [IsAuthenticated, IsBider]

    def post(self, request):
        serializer = AddBiddingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(bidderId=request.user)   # <-- set bidderId here
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class UpdatingView(APIView):
    permission_classes = [IsAuthenticated, IsApprover]

    def patch(self,request,pk):
        try:
            Bidding=BiddingModel.objects.get(pk=pk)
        except BiddingModel.DoesNotExist:
            return Response({'message':'Not Found'},status=status.HTTP_404_NOT_FOUND)
        serializer = BiddingListSerializer(Bidding,data=request.data,partial=True)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class DeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self,request,pk):
        try:
            bidding = BiddingModel.objects.get(pk=pk)
        except BiddingModel.DoesNotExist:
            return Response({'message':'Not Found'},status=status.HTTP_404_NOT_FOUND)
        user=request.user
        if(user.role.roleName=="APPROVER" or user==bidding.bidderId):
            bidding.delete()
            return Response({'Message':'Deleted Sucessfully'},status=status.HTTP_204_NO_CONTENT)
        return Response({'Message':'You Do not have permission'},status=status.HTTP_203_FORBIDDEN)

class ListView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        amount=request.query_params.get('bidAmount')
        if(amount is not None):
            bidding=BiddingModel.objects.filter(bidAmount__gt=amount)
            serializer=AddBiddingSerializer(bidding,many=True)
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response({'message':'amount is required in query'},status=status.HTTP_400_BAD_REQUEST)