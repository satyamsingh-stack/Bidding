from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

class RoleModel(models.Model):
    roleName=models.CharField(max_length=255,unique=True)

class UserManager(BaseUserManager):
    def create_user(self,email,password=None,**extra_fields):
        if(not email):
            raise ValueError('Email is required')
        email=self.normalize_email(email=email)
        user=self.model(email=email,**extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

class UserModel(AbstractBaseUser):
    userName=models.CharField(max_length=255)
    companyName=models.CharField(max_length=255)
    email=models.EmailField(unique=True)
    role=models.ForeignKey(RoleModel,on_delete=models.CASCADE)

    objects=UserManager()
    USERNAME_FIELD='email'

class BiddingModel(models.Model):
    biddingId=models.IntegerField(unique=True)
    projectName=models.CharField(max_length=255,default="Metro Phase V 2025")
    bidAmount=models.FloatField()
    yearsToComplete=models.FloatField()
    dateOfBidding=models.DateField(auto_now_add=True)
    status=models.CharField(max_length=255,default='pending')
    bidderId=models.ForeignKey(UserModel,on_delete=models.CASCADE)
