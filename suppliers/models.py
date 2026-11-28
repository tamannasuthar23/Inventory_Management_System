from django.db import models

from django.contrib.auth.models import User

class Supplier(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='vendor_suppliers')
	name = models.CharField(max_length=200)
	contact_email = models.EmailField(max_length=200)
	phone_number = models.CharField(max_length=20)
	product_types = models.CharField(max_length=200, blank=True)
	address = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.name
