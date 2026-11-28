from django.shortcuts import render, redirect
from products.models import Category
from django.db.models import Count, ProtectedError
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt

# List categories and handle add via modal
@csrf_exempt
def category_list(request):
    if request.method == 'POST':
        # Handle delete
        delete_id = request.POST.get('delete_category_id')
        if delete_id:
            try:
                Category.objects.filter(id=delete_id, user=request.user).delete()
                messages.success(request, "Category deleted successfully.")
            except ProtectedError:
                messages.error(request, "Cannot delete this category because it contains active products. Please delete or move those products first.")
            return redirect('category_list')
        # Handle add
        name = request.POST.get('category_name')
        if name and not Category.objects.filter(name__iexact=name, user=request.user).exists():
            Category.objects.create(name=name, user=request.user)
            return redirect('category_list')
    categories = Category.objects.filter(user=request.user).annotate(product_count=Count('product')).order_by('name')
    return render(request, 'categories/category_list.html', {'categories': categories})

def add_category(request):
    if request.method == 'POST':
        name = request.POST.get('category_name')
        if name and not Category.objects.filter(name__iexact=name, user=request.user).exists():
            Category.objects.create(name=name, user=request.user)
    return redirect('category_list')
