from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from datetime import date

from products.models import Product, Category
from sales.models import SaleOrder
from .models import StoreSetting

@login_required
def dashboard(request):
    if request.method == 'POST':
        delete_id = request.POST.get('delete_product_id')
        if delete_id:
            Product.objects.filter(id=delete_id, user=request.user).delete()
            return redirect('dashboard')
    
    total_products = Product.objects.filter(user=request.user).count()
    total_categories = Category.objects.filter(user=request.user).count()
    low_stock = Product.objects.filter(user=request.user, opening_stock__lte=5).count()
    
    today = date.today()
    today_revenue_agg = SaleOrder.objects.filter(user=request.user, sale_date=today).aggregate(Sum('total_amount'))
    today_revenue = today_revenue_agg['total_amount__sum'] or 0.00
    products = Product.objects.filter(user=request.user).order_by('-created_at')
    low_stock_alerts = Product.objects.filter(user=request.user, opening_stock__lte=5).values('id', 'name', 'opening_stock', 'category__name')
    context = {
        "total_products": total_products,
        "total_categories": total_categories,
        "low_stock": low_stock,
        "today_revenue": today_revenue,
        "products": products,
        "low_stock_alerts": low_stock_alerts,
        "user": request.user
    }
    return render(request, "dashboard/dashboard.html", context)

from .models import StoreSetting
from django.contrib import messages

@login_required
def settings_view(request):
    settings = StoreSetting.get_settings(request.user)
    
    if request.method == 'POST':
        current_pass = request.POST.get('current_password')
        new_pass = request.POST.get('new_password')
        confirm_pass = request.POST.get('confirm_password')

        if not request.user.check_password(current_pass):
            messages.error(request, 'Incorrect current password.')
        elif new_pass != confirm_pass:
            messages.error(request, 'New passwords do not match.')
        elif len(new_pass) < 6:
            messages.error(request, 'Password must be at least 6 characters.')
        else:
            request.user.set_password(new_pass)
            request.user.save()
            from django.contrib.auth import update_session_auth_hash
            update_session_auth_hash(request, request.user)
            messages.success(request, 'Password changed successfully.')
        return redirect('settings')
        
    return render(request, 'dashboard/settings.html', {'settings': settings})
