from django.shortcuts import render
from .models import Product


def home(request):
    products = Product.objects.prefetch_related("images").order_by("-created_at")
    return render(
        request,
        "store/home.html",
        {
            "products": products,
            "brand_name": "VIRELI",
            "instagram_handle": "vireli.byzay",
        },
    )
