import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Inventory_Management_System.settings')
django.setup()

from dashboard.models import StoreSetting

# Update all existing store settings to use Rupee
settings = StoreSetting.objects.all()
for s in settings:
    if s.currency_symbol == '$':
        s.currency_symbol = '₹'
        s.save()

print("Successfully updated existing shops to use Rupee! ₹")
