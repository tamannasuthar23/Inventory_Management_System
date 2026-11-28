from django.db import models
from django.contrib.auth.models import User

class Shop(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE)

    shop_name = models.CharField(max_length=200)
    owner_name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=15)

    def __str__(self):
        return self.shop_name