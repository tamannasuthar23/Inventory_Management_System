import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Inventory_Management_System.settings')
django.setup()

from django.contrib.auth.models import User
from dashboard.models import StoreSetting

# Cleanup old settings that aren't linked
StoreSetting.objects.filter(user__isnull=True).delete()

# Give each user their own copy
for user in User.objects.all():
    if hasattr(user, 'shop'):
        shop_type = 'GENERAL'
        email = user.email.lower()
        if 'riddhiprajapati9207@gmail.com' in email and '+1' not in email:
            shop_type = 'GROCERY'
        elif '+1' in email:
            shop_type = 'ELECTRONICS'
            
        setting, created = StoreSetting.objects.get_or_create(user=user)
        setting.shop_name = user.shop.shop_name
        setting.shop_type = shop_type
        setting.save()
        print(f"Created/Updated setting for {email}: {setting.shop_name} ({setting.shop_type})")
