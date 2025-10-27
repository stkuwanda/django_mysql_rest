from django.shortcuts import render
from rest_framework import viewsets
from .models import Member
from .serializers import MemberSerializer

# Create your views here.
# This approach is called ViewSet/ModelViewSet that provides default implementations for standard actions like list, create, retrieve, update, and destroy.
class MemberViewSet(viewsets.ModelViewSet): # API endpoint that allows member to be viewed or edited
  queryset = Member.objects.all() # get all member objects from db and store in queryset. 
  serializer_class = MemberSerializer # specify serializer to be used to convert model instances to JSON fromat and vice-versa
