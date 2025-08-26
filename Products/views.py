from django.shortcuts import render
from .models import Product
# Create your views here.
def product (request):
    return render(request, 'Products/product.html')

x={'pro':Product.objects.all()}

def products (request):
    return render(request, 'Products/products.html',x)

