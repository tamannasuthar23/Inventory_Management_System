import os
import django
from datetime import date
from decimal import Decimal

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Inventory_Management_System.settings')
django.setup()

from products.models import Category, Product
from products.models import Supplier as ProdSupplier
from suppliers.models import Supplier as GlobalSupplier
from purchases.models import PurchaseOrder, PurchaseItem
from sales.models import SaleOrder, SaleItem

cat_grocery, _ = Category.objects.get_or_create(name="Groceries (Food)")
cat_elec, _ = Category.objects.get_or_create(name="Electronics (Gadgets)")
cat_apparel, _ = Category.objects.get_or_create(name="Clothing & Apparel")

# Create in products app
prod_supplier, _ = ProdSupplier.objects.get_or_create(
    name="Global Wholesale Distributors",
    defaults={"contact_info": "distributors@global.com | 1-800-555-0199"}
)

# Create in suppliers app
glob_supplier, _ = GlobalSupplier.objects.get_or_create(
    name="Global Wholesale Distributors",
    defaults={"contact_email": "distributors@global.com", "phone_number": "1-800-555-0199"}
)

p1, _ = Product.objects.get_or_create(
    sku="GROC-001",
    defaults={
        "name": "Aashirvaad Whole Wheat Atta",
        "brand": "Aashirvaad",
        "category": cat_grocery,
        "unit": "5kg Pack",
        "opening_stock": 50,
        "buying_price": Decimal("150.00"),
        "selling_price": Decimal("200.00"),
        "supplier": prod_supplier,
        "description": "Premium quality wheat flour"
    }
)

p2, _ = Product.objects.get_or_create(
    sku="ELEC-002",
    defaults={
        "name": "Sony Wireless Headphones",
        "brand": "Sony",
        "category": cat_elec,
        "model_number": "WH-1000XM5",
        "unit": "1 Box",
        "opening_stock": 15,
        "buying_price": Decimal("20000.00"),
        "selling_price": Decimal("25000.00"),
        "warranty": "1 Year",
        "supplier": prod_supplier,
    }
)

p3, _ = Product.objects.get_or_create(
    sku="APP-003",
    defaults={
        "name": "Levi's 501 Original Fit Jeans",
        "brand": "Levi's",
        "category": cat_apparel,
        "unit": "Size M, L",
        "opening_stock": 30,
        "buying_price": Decimal("1500.00"),
        "selling_price": Decimal("3000.00"),
        "warranty": "Machine Wash",
        "supplier": prod_supplier,
    }
)

if not PurchaseOrder.objects.filter(invoice_number="INV-998877").exists():
    try:
        po = PurchaseOrder.objects.create(
            invoice_number="INV-998877",
            supplier=glob_supplier,
            purchase_date=date.today(),
            total_amount=Decimal("200000.00")
        )
        PurchaseItem.objects.create(
            order=po,
            category=cat_elec,
            product=p2,
            quantity=10,
            price=Decimal("20000.00")
        )
        p2.opening_stock += 10
        p2.save()
    except Exception as e:
        print(f"Error making PO: {e}")

if not SaleOrder.objects.filter(customer_name="John Doe (Walk-in)").exists():
    try:
        sale = SaleOrder.objects.create(
            customer_name="John Doe (Walk-in)",
            sale_date=date.today(),
            total_amount=Decimal("3400.00"),
            total_profit=Decimal("1600.00")
        )
        SaleItem.objects.create(
            order=sale,
            product=p1,
            quantity=2,
            price=Decimal("400.00"),
            profit=Decimal("100.00")
        )
        p1.opening_stock -= 2
        p1.save()

        SaleItem.objects.create(
            order=sale,
            product=p3,
            quantity=1,
            price=Decimal("3000.00"),
            profit=Decimal("1500.00")
        )
        p3.opening_stock -= 1
        p3.save()
    except Exception as e:
        print(f"Error making Sale: {e}")

print("Dummy data successfully generated!")
