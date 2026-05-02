from django.contrib import admin

# Register your models here.
from User.models import CustomUser,Role

admin.site.register(CustomUser)
admin.site.register(Role)