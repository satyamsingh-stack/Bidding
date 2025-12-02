"""
URL configuration for Bidding project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import *

urlpatterns = [
    path('roleCreation/',AddingRoleView.as_view()),   #working
    path('reg/',RegistrationView.as_view()),            #working
    path('login/',LoginView.as_view()),     #working
    path('addingBider/',AddingBidder.as_view()),    #working\
    path('parialUpdate/<int:pk>/',UpdatingView.as_view()),  #working
    path('deleteop/<int:pk>/',DeleteView.as_view()),    #working
    path('listview/',ListView.as_view()),   #working
    path('admin/', admin.site.urls),
]
