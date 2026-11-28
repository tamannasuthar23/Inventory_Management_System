from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from decimal import Decimal
import json
from .models import PurchaseOrder, PurchaseItem
from products.models import Product, Category
from suppliers.models import Supplier

@login_required
def purchase_stock_view(request):
    suppliers = Supplier.objects.filter(user=request.user)
    categories = Category.objects.filter(user=request.user)
    products = Product.objects.filter(user=request.user)

    if request.method == 'POST':
        supplier_id = request.POST.get('supplier')
        purchase_date_str = request.POST.get('date', '')
        cart_data = request.POST.get('cart_items', '[]')
        
        purchase_date = timezone.now().date()
        if purchase_date_str:
            purchase_date = purchase_date_str

        try:
            items = json.loads(cart_data)
        except json.JSONDecodeError:
            items = []

        if not items:
            messages.error(request, 'No items in the purchase order.')
            return redirect('purchases:purchase_stock')

        supplier = None
        if supplier_id:
            supplier = Supplier.objects.filter(id=supplier_id, user=request.user).first()

        order = PurchaseOrder.objects.create(
            user=request.user,
            supplier=supplier,
            purchase_date=purchase_date,
            total_amount=0
        )

        total_amount = Decimal('0.00')

        for item in items:
            product_id = item.get('product_id')
            quantity = int(item.get('quantity', 0))

            if quantity <= 0:
                continue

            try:
                product = Product.objects.get(id=product_id, user=request.user)
            except Product.DoesNotExist:
                continue

            item_price = Decimal(product.buying_price) * Decimal(quantity)

            PurchaseItem.objects.create(
                order=order,
                category=product.category,
                product=product,
                quantity=quantity,
                price=item_price
            )

            product.opening_stock += quantity
            product.save()

            total_amount += item_price

        order.total_amount = total_amount
        order.save()

        messages.success(request, 'Purchase order completed and stock updated successfully.')
        return redirect('purchases:purchase_history')

    return render(request, 'purchases/purchase_stock.html', {
        'suppliers': suppliers,
        'categories': categories,
        'products': products,
        'today': timezone.now().date().strftime('%Y-%m-%d')
    })

@login_required
def purchase_history_view(request):
    query = request.GET.get('q', '').strip()
    orders = PurchaseOrder.objects.filter(user=request.user)
    
    if query:
        orders = orders.filter(supplier__name__icontains=query)
        
    orders = orders.order_by('-created_at')
    return render(request, 'purchases/purchase_history.html', {
        'orders': orders,
        'search_query': query
    })
