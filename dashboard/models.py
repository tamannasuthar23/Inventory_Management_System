from django.db import models
from django.contrib.auth.models import User

class StoreSetting(models.Model):
    SHOP_TYPE_CHOICES = [
        ('ELECTRONICS', 'Electronics & Appliances'),
        ('GROCERY', 'Grocery & Supermarket'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True, related_name='store_setting')
    shop_name = models.CharField(max_length=200, default='Inventory System')
    currency_symbol = models.CharField(max_length=10, default='₹')
    shop_type = models.CharField(max_length=50, choices=SHOP_TYPE_CHOICES, default='GROCERY')
    address = models.TextField(blank=True, null=True)
    contact_phone = models.CharField(max_length=50, blank=True, null=True)
    
    @classmethod
    def get_settings(cls, user=None):
        if user and user.is_authenticated:
            obj, created = cls.objects.get_or_create(user=user)
            if created and not obj.shop_name:
                obj.shop_name = getattr(user, 'username', 'Inventory System')
                obj.save()
            return obj
        # Fallback for anonymous users or when no user is provided
        return cls(shop_name='Inventory System')

    def __str__(self):
        return self.shop_name
