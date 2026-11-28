import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Inventory_Management_System.settings')
django.setup()

from products.models import Category, Product
from products.models import Supplier as ProdSupplier
from suppliers.models import Supplier as GlobalSupplier
from purchases.models import PurchaseOrder, PurchaseItem
from sales.models import SaleOrder, SaleItem

# Delete transactions first
SaleOrder.objects.all().delete()
SaleItem.objects.all().delete()
PurchaseOrder.objects.all().delete()
PurchaseItem.objects.all().delete()

# Delete product data
Product.objects.all().delete()
Category.objects.all().delete()

# Delete suppliers
ProdSupplier.objects.all().delete()
GlobalSupplier.objects.all().delete()

print("All dummy data and transactional data has been completely erased!")
