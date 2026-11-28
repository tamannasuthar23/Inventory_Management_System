from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('add/', views.sales_entry_view, name='sales_entry'),
    path('', views.sales_history_view, name='sales_history'),
]
