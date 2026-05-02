from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Blog, Comment, Category
from .serializer import BlogSerializer, CommentSerializer, CategorySerializer

class BlogViewSet(viewsets.ModelViewSet):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer  
    permission_classes = []  # Allow unrestricted access
    authentication_classes = []

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer  
    permission_classes = []  # Allow unrestricted access
    authentication_classes = []

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer  
    permission_classes = []  # Allow unrestricted access
    authentication_classes = []

