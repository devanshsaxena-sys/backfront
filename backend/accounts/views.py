from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import  api_view,permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

@csrf_exempt
@api_view(['POST'])
@permission_classes([AllowAny])
def signup_view(request):
    username=request.data.get('username')
    password=request.data.get('password')
    email=request.data.get('email')
    if not username or not password:
        return Response({'error':'username and password are required'},status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
        return Response({'error':'username already taken'},status=status.HTTP_400_BAD_REQUEST)
    user=User.objects.create_user(username=username,password=password,email=email)
    login(request,user)
    return Response({'message':'User created and logged in','username':user.username})
@csrf_exempt
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    username=request.data.get('username')
    password=request.data.get('password')
    if not username or not password:
        return Response({'error':'username and password required'},status=status.HTTP_400_BAD_REQUEST)
    user=authenticate(request,username=username,password=password)
    if user is None:
        return Response({'error':'invalid credentials'},status=status.HTTP_401_UNAUTHORIZED)
    login(request,user)
    return Response({'message':'logged in','username':user.username})

@api_view(['POST'])
def logout_view(request):
    logout(request)
    return Response({'message':'logged out'})

@api_view(['GET'])
def main_view(request):
    if not request.user or not request.user.is_authenticated:
        return Response({'error':'not authenticated'},status=status.HTTP_401_UNAUTHORIZED)
    return Response({'message':'Welcome to the main page,{request.user.username}!'})