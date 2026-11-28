from django.urls import path
from . import views

app_name = 'purchases'

urlpatterns = [
    path('add/', views.purchase_stock_view, name='purchase_stock'),
    path('', views.purchase_history_view, name='purchase_history'),
]
