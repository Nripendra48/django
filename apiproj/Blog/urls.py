from django.urls import path
from . import views
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'blogs', views.BlogViewSet)
router.register(r'comments', views.CommentViewSet) 
router.register(r'categories', views.CategoryViewSet)

urlpatterns = [
    
]

urlpatterns += [
    path('api/v1/', include(router.urls)),
]
