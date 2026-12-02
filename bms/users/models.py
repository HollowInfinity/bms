from django.db import models
from django.contrib.auth.models import AbstractUser

class UserBMS(AbstractUser):
    note = models.TextField("Примечание", blank=True, null=True)
