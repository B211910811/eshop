from django.shortcuts import render, get_object_or_404
from .models import Product

# Create your views here.
def home(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'home.html', context)

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    related_products = Product.objects.exclude(id=product.id)[:4]

    context = {
        'product': product,
        'related_products': related_products
    }

    return render(request, 'product_detail.html', context)
def about(request):
    return render(request, 'about.html')