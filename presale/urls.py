"""
URL configuration for presale app.
"""
from django.urls import path
from . import views

app_name = 'presale'

urlpatterns = [
    path('', views.index, name='index'),
    path('api/orders/create/', views.create_order, name='create_order'),
    path('payment/callback/', views.payment_callback, name='payment_callback'),
]
