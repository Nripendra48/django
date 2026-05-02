from rest_framework.permissions import BasePermission
from User.models import Role

class CanLoginPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False
        role = getattr(user, 'role', None)
        if not role:
            return False
        return Role.objects.filter(role=role, can_login=True).exists()

# class IsAdminPermission(BasePermission):
#     def has_permission(self,request,view):
#         user = request.user
#         if not user.is_authenticated:
#             return False
#         role = getattr(user,'role',None)
#         if not role:
#             return False
#         return role.name.lower() in ['admin', 'staff', 'user']
        
class IsAdminPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False

        role = getattr(user, 'role', None)
        if not role:
            return False

        return role.name.strip().lower() in ['admin', 'staff']