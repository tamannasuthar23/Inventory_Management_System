import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Inventory_Management_System.settings')
django.setup()

from dashboard.models import StoreSetting

# Just fetch all Store Settings to see what we have
settings = StoreSetting.objects.all()
print("=== All Store Settings in DB ===")
for s in settings:
    print(f"ID: {s.id} | Shop Name: {s.shop_name} | Type: {s.shop_type}")
