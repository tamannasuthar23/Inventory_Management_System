from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from sales.models import SaleOrder, SaleItem
from products.models import Product
from django.db.models import Sum
from datetime import date, timedelta

@login_required
def reports_dashboard_view(request):
    # Get current filter from request
    period = request.GET.get('period', 'month') # default to this month
    today = date.today()
    start_date = None

    if period == 'day':
        start_date = today
    elif period == 'week':
        start_date = today - timedelta(days=7)
    elif period == 'month':
        start_date = today.replace(day=1) # First day of current month
    elif period == 'year':
        start_date = today.replace(month=1, day=1) # First day of current year
    
    # Filter SaleOrders
    orders_qs = SaleOrder.objects.filter(user=request.user)
    if start_date:
        orders_qs = orders_qs.filter(sale_date__gte=start_date)

    total_sales_revenue = orders_qs.aggregate(total=Sum('total_amount'))['total'] or 0
    total_profit = orders_qs.aggregate(total=Sum('total_profit'))['total'] or 0
    total_orders = orders_qs.count()

    # Filter Best Sellers based on the same period
    items_qs = SaleItem.objects.filter(order__user=request.user, is_returned=False)
    if start_date:
        items_qs = items_qs.filter(order__sale_date__gte=start_date)

    best_sellers = items_qs.values(
        'product__name', 'product__sku'
    ).annotate(
        total_quantity_sold=Sum('quantity'),
        total_revenue=Sum('price'),
        total_profit=Sum('profit')
    ).order_by('-total_quantity_sold')[:5]

    low_stock_products = Product.objects.filter(user=request.user, opening_stock__lte=5).order_by('opening_stock')[:10]

    context = {
        'total_revenue': total_sales_revenue,
        'total_profit': total_profit,
        'total_orders': total_orders,
        'best_sellers': best_sellers,
        'low_stock_products': low_stock_products,
        'current_period': period,
    }

    return render(request, 'reports/report_dashboard.html', context)
