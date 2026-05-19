from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),

    path('cart/', views.cart_view, name='cart'),

    path('add-stock/<int:id>/', views.add_stock, name='add_stock'),

    path('remove/<int:id>/', views.remove_item, name='remove_item'),

    path('decrease/<int:id>/', views.decrease_qty, name='decrease_qty'),

    path('sell/<int:id>/', views.sell, name='sell'),
path('sell/<int:id>/<int:qty>/', views.sell_medicine, name='sell_medicine'),
    path('bill/', views.generate_bill, name='bill'),
]
