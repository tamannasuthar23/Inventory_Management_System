from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
	name = models.CharField(max_length=100)

	def __str__(self):
		return self.name

class Supplier(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=200)
    contact_info = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Product(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
	name = models.CharField(max_length=200)
	brand = models.CharField(max_length=100, default='')
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	model_number = models.CharField(max_length=100, blank=True, default='')
	sku = models.CharField(max_length=100, unique=True)
	unit = models.CharField(max_length=50, default="Piece")
	opening_stock = models.PositiveIntegerField(default=0)
	buying_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
	selling_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
	warranty = models.CharField(max_length=100, blank=True, default='')
	supplier = models.ForeignKey(Supplier, on_delete=models.SET_NULL, null=True, blank=True)
	description = models.TextField(blank=True, default='')
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.name
