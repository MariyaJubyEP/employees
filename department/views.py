from django.shortcuts import render

from department.serializers import EmployeeSerializer
from department.models import Employee
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
class EmployeeView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


#search using apiview class
from django.db.models import Q
class SearchView(APIView):
    def get(self,request):
        query=self.request.query_params.get('search')
        if query:
            b = Employee.objects.filter(Q(name__icontains=query) |
                                     Q(department__icontains=query) |
                                     Q(salary__icontains=query))
            if not b.exists():
                return Response({'messages': "Not found"}, status=status.HTTP_200_OK)

            empl=EmployeeSerializer(b,many=True)
            return Response(empl.data,status=status.HTTP_200_OK)
        else:
            return Response({'messages':"Not found"},status=status.HTTP_200_OK)

from django.contrib.auth.models import User
from department.serializers import UserSerializer
class UserView(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self,request):
        self.request.user.auth_token.delete()
        return Response({'messages': "Not found"}, status=status.HTTP_200_OK)


