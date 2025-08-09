from django.urls import path
from . import views

urlpatterns = [
    # Static pages
    path('home/', views.home, name='home'),
    path('about/', views.about_view, name='about'),
    path('offers/', views.offers_view, name='offers'),
    path('contact/', views.contact_view, name='contact'),

    # Product category pages
    path('pampers/', views.pampers_view, name='pampers'),
    path('boys-fashion/', views.boys_fashion_view, name='boys_fashion'),
    path('girls-fashion/', views.girls_fashion_view, name='girls_fashion'),
    path('soap/', views.soap_view, name='soap'),
    path('stroller/', views.stroller_view, name='stroller'),
    path('bottle/', views.bottle_view, name='bottle'),

    # Cart system pages (shop/add_to_cart.html, shop/checkout.html)
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),           # -> templates/shop/add_to_cart.html
    path('update-quantity/<int:item_id>/', views.update_quantity, name='update_quantity'),
    path('checkout/', views.checkout_view, name='checkout'),               # -> templates/shop/checkout.html
    path('remove-item/<int:item_id>/', views.remove_cart_item, name='remove_cart_item'),
    path('payment/', views.payment, name='payment'),
    path('place-order/', views.place_order, name='place_order'),

    path('register/', views.register_view, name='register'),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
 # Buy now page (separate from cart)
    path('buy-now/', views.buy_now, name='buy_now'),        # -> templates/shop/buy_now.html

    path('about/', views.about, name='about')

]
