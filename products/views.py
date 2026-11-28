from django.shortcuts import render, redirect
from django.db.models import Q
from products.models import Product, Category
from suppliers.models import Supplier

def product_list(request):
	query = request.GET.get('q', '').strip()
	if request.method == 'POST':
		delete_id = request.POST.get('delete_product_id')
		if delete_id:
			Product.objects.filter(id=delete_id, user=request.user).delete()
			return redirect('product_list')
	
	products = Product.objects.filter(user=request.user)
	if query:
		products = products.filter(
			Q(name__icontains=query) |
			Q(brand__icontains=query) |
			Q(category__name__icontains=query)
		)
	products = products.order_by('-created_at')
	return render(request, 'products/product_list.html', {'products': products, 'search_query': query})

def add_product(request):
	categories = Category.objects.filter(user=request.user)
	suppliers = Supplier.objects.filter(user=request.user)
	if request.method == 'POST':
		name = request.POST['product_name']
		brand = request.POST['brand']
		category_id = request.POST['category']
		model_number = request.POST.get('model_number', '')
		sku = request.POST.get('sku', '')
		unit = request.POST.get('unit', 'Piece')
		opening_stock = request.POST.get('opening_stock', 0) or 0
		buying_price = request.POST.get('buying_price', 0.00) or 0.00
		selling_price = request.POST.get('selling_price', 0.00) or 0.00
		warranty = request.POST.get('warranty', '')
		supplier_id = request.POST.get('supplier', None)
		description = request.POST.get('description', '')

		try:
			category = Category.objects.get(id=category_id)
			supplier = None
			if supplier_id and supplier_id.strip():
				supplier = Supplier.objects.get(id=supplier_id)

			# Generate SKU if not provided
			if not sku.strip():
				import uuid
				sku = f"PROD-{uuid.uuid4().hex[:8].upper()}"

			Product.objects.create(
				user=request.user,
				name=name,
				brand=brand,
				category=category,
				model_number=model_number,
				sku=sku,
				unit=unit,
				opening_stock=int(opening_stock),
				buying_price=float(buying_price),
				selling_price=float(selling_price),
				warranty=warranty,
				supplier=supplier,
				description=description
			)
			return redirect('dashboard')  # Redirect to dashboard to see updated stats
		except Exception as e:
			# Handle errors - could add error messages
			pass

	return render(request, 'products/add_product.html', {'categories': categories, 'suppliers': suppliers})

def edit_product(request, product_id):
	try:
		product = Product.objects.get(id=product_id, user=request.user)
	except Product.DoesNotExist:
		return redirect('product_list')
	
	categories = Category.objects.filter(user=request.user)
	suppliers = Supplier.objects.filter(user=request.user)
	
	if request.method == 'POST':
		name = request.POST['product_name']
		brand = request.POST['brand']
		category_id = request.POST['category']
		model_number = request.POST.get('model_number', '')
		sku = request.POST.get('sku', '')
		unit = request.POST.get('unit', 'Piece')
		opening_stock = request.POST.get('opening_stock', 0) or 0
		buying_price = request.POST.get('buying_price', 0.00) or 0.00
		selling_price = request.POST.get('selling_price', 0.00) or 0.00
		warranty = request.POST.get('warranty', '')
		supplier_id = request.POST.get('supplier', None)
		description = request.POST.get('description', '')

		try:
			category = Category.objects.get(id=category_id)
			supplier = None
			if supplier_id and supplier_id.strip():
				supplier = Supplier.objects.get(id=supplier_id)

			product.name = name
			product.brand = brand
			product.category = category
			product.model_number = model_number
			product.sku = sku
			product.unit = unit
			product.opening_stock = int(opening_stock)
			product.buying_price = float(buying_price)
			product.selling_price = float(selling_price)
			product.warranty = warranty
			product.supplier = supplier
			product.description = description
			product.save()
			
			return redirect('product_list')
		except Exception as e:
			# Handle errors
			pass

	return render(request, 'products/edit_product.html', {
		'product': product,
		'categories': categories, 
		'suppliers': suppliers
	})
