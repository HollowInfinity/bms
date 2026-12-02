from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import UserBMS


UserAdmin.fieldsets += (("Дополнительная информация",{"fields":("note",)},),)

admin.site.register(UserBMS,UserAdmin)