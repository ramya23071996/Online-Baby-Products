from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST
from .models import CartItem, Coupon, Product
from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm, LoginForm


def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'shop/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'shop/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def home(request):
    return render(request, 'shop/home.html')

def about_view(request):
    return render(request, 'shop/about.html')

def offers_view(request):
    return render(request, 'shop/offers.html')

def contact_view(request):
    if request.method == 'POST':
        # process form data
        messages.success(request, "Your message has been sent!")
        return redirect('contact')
    return render(request, 'shop/contact.html')



@login_required
def add_to_cart(request):
    if request.method == "POST":
        product_name = request.POST.get("product_name")
        price = request.POST.get("price")
        image_path = request.POST.get("image")

        if not product_name or not price:
            return redirect('home')

        # Convert price to Decimal
        price = Decimal(price)

        # Try to get the exact product (name + price + image)
        product, created = Product.objects.get_or_create(
            name=product_name,
            price=price,
            image=image_path
        )

        # Create or update CartItem
        cart_item, created = CartItem.objects.get_or_create(product=product)
        if not created:
            cart_item.quantity += 1
        cart_item.save()

        return redirect('add_to_cart')

    # GET request
    cart_items = CartItem.objects.all()
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    discount = 0
    total = subtotal - discount

    return render(request, 'shop/add_to_cart.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'discount': discount,
        'total': total,
        'range': range(1, 11),
    })
def buy_now(request):
    return render(request, 'shop/buy_now.html')

# ✅ Checkout page
def checkout_view(request):
    return render(request, 'shop/checkout.html')

# ✅ Update cart quantity
def update_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    quantity = int(request.GET.get('quantity', 1))
    item.quantity = quantity
    item.save()
    return redirect('add_to_cart')

# Category views (unchanged)
def pampers_view(request): 
    return render(request, 'shop/pampers.html')
def boys_fashion_view(request):
    return render(request, 'shop/boys.html')
def girls_fashion_view(request): 
    return render(request, 'shop/girls.html')
def soap_view(request):
    return render(request, 'shop/soap.html')
def stroller_view(request):
    return render(request, 'shop/stroller.html')
def bottle_view(request): 
    return render(request, 'shop/bottle.html')

def remove_cart_item(request, item_id):
    CartItem.objects.filter(id=item_id).delete()
    return redirect('add_to_cart')

def payment(request):
    # Calculate totals from cart
    cart_items = CartItem.objects.all()
    subtotal = sum(item.product.price * item.quantity for item in cart_items)
    discount = 0
    total = subtotal - discount

    return render(request, 'shop/payment.html', {
        'total': total
    })

def place_order(request):
    return render(request, 'shop/order_confirmed.html')


def about(request):
    return render(request, 'shop/about.html')
