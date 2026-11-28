from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from decimal import Decimal
import json
from .models import SaleOrder, SaleItem
from products.models import Product

@login_required
def sales_entry_view(request):
    products = Product.objects.filter(user=request.user)

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name', '')
        sale_date_str = request.POST.get('date', '')
        cart_data = request.POST.get('cart_items', '[]')
        
        sale_date = timezone.now().date()
        if sale_date_str:
            sale_date = sale_date_str
            
        try:
            items = json.loads(cart_data)
        except json.JSONDecodeError:
            items = []

        if not items:
            messages.error(request, 'No items in the cart.')
            return redirect('sales:sales_entry')

        order = SaleOrder.objects.create(
            user=request.user,
            customer_name=customer_name,
            sale_date=sale_date,
            total_amount=0,
            total_profit=0
        )

        total_amount = Decimal('0.00')
        total_profit = Decimal('0.00')

        for item in items:
            product_id = item.get('product_id')
            quantity = int(item.get('quantity', 0))

            if quantity <= 0:
                continue

            try:
                product = Product.objects.get(id=product_id, user=request.user)
            except Product.DoesNotExist:
                continue

            if product.opening_stock < quantity:
                messages.error(request, f'Not enough stock for {product.name}.')
                order.delete()
                return redirect('sales:sales_entry')

            item_price = Decimal(product.selling_price) * Decimal(quantity)
            item_profit = item_price - (Decimal(product.buying_price) * Decimal(quantity))

            SaleItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=item_price,
                profit=item_profit
            )

            product.opening_stock -= quantity
            product.save()

            total_amount += item_price
            total_profit += item_profit

        order.total_amount = total_amount
        order.total_profit = total_profit
        order.save()

        messages.success(request, 'Order completed successfully.')
        return redirect('sales:sales_history')

    return render(request, 'sales/sales_entry.html', {
        'products': products,
        'today': timezone.now().date().strftime('%Y-%m-%d')
    })

@login_required
def sales_history_view(request):
    query = request.GET.get('q', '').strip()
    orders = SaleOrder.objects.filter(user=request.user)
    
    if query:
        orders = orders.filter(customer_name__icontains=query)
        
    orders = orders.order_by('-created_at')
    return render(request, 'sales/sales_history.html', {
        'orders': orders,
        'search_query': query
    })
