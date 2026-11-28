from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Supplier
from products.models import Category
from django.views.decorators.csrf import csrf_protect

@csrf_protect
def supplier_list(request):
    query = request.GET.get('q', '').strip()
    if request.method == 'POST' and 'delete_supplier_id' in request.POST:
        supplier = get_object_or_404(Supplier, id=request.POST['delete_supplier_id'], user=request.user)
        supplier.delete()
        return redirect('supplier_list')
    
    suppliers = Supplier.objects.filter(user=request.user)
    if query:
        suppliers = suppliers.filter(
            Q(name__icontains=query) |
            Q(product_types__icontains=query)
        )
    suppliers = suppliers.order_by('-created_at')
    return render(request, 'suppliers/supplier_list.html', {'suppliers': suppliers, 'search_query': query})

@csrf_protect
def add_supplier(request):
    categories = Category.objects.filter(user=request.user)
    if request.method == 'POST':
        name = request.POST.get('name')
        contact_email = request.POST.get('contact_email')
        phone_number = request.POST.get('phone_number')
        product_types = ", ".join(request.POST.getlist('product_types'))
        address = request.POST.get('address')
       
        Supplier.objects.create(
            user=request.user,
            name=name,
            contact_email=contact_email,
            phone_number=phone_number,
            product_types=product_types,
            address=address,
         
        )
        return redirect('supplier_list')
    return render(request, 'suppliers/add_supplier.html', {'categories': categories})

@csrf_protect
def edit_supplier(request, supplier_id):
    supplier = get_object_or_404(Supplier, id=supplier_id, user=request.user)
    categories = Category.objects.filter(user=request.user)
    if request.method == 'POST':
        supplier.name = request.POST.get('name')
        supplier.contact_email = request.POST.get('contact_email')
        supplier.phone_number = request.POST.get('phone_number')
        supplier.product_types = ", ".join(request.POST.getlist('product_types'))
        supplier.address = request.POST.get('address')
        supplier.save()
        return redirect('supplier_list')
    return render(request, 'suppliers/add_supplier.html', {'supplier': supplier, 'edit': True, 'categories': categories})
