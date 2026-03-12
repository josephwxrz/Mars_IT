from django.shortcuts import render , get_object_or_404
from .models import Product, Category

def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, "home.html", {"products": products, "categories": categories})


def product_detail(request, product_slug):
    product = get_object_or_404(Product, slug=product_slug)
    return render(request, "product_detail.html", {"product": product})





