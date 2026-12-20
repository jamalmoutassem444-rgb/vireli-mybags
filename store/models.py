from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ("bags", "حقائب"),
        ("devices", "أجهزة"),
    ]

    name = models.CharField("اسم المنتج", max_length=200)
    category = models.CharField(
        "القسم", max_length=20, choices=CATEGORY_CHOICES, default="bags"
    )
    price = models.DecimalField("السعر", max_digits=10, decimal_places=2)
    description = models.TextField("الوصف", blank=True)
    image = models.ImageField("صورة المنتج", upload_to="products/", blank=True, null=True)
    phone_number = models.CharField("رقم التواصل", max_length=30, blank=True)
    created_at = models.DateTimeField("تاريخ الإضافة", auto_now_add=True)

    def __str__(self):
        return self.name