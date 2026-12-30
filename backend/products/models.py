from django.db import models


class Category(models.Model):

    name = models.CharField(
        max_length=80,
        unique=True
    )

    description = models.TextField(
        null=True,
        blank=True
    )

    image_url = models.TextField(
        null=True,
        blank=True
    )

    variant_options = models.JSONField(
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "categories"

    def __str__(self):
        return self.name

class Product(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products"
    )

    name = models.CharField(max_length=150)

    description = models.TextField(
        null=True,
        blank=True
    )

    material = models.CharField(
        max_length=80,
        null=True,
        blank=True
    )

    purity = models.CharField(
        max_length=40,
        null=True,
        blank=True
    )

    weight_g = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True
    )

    base_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    images = models.JSONField(
        null=True,
        blank=True
    )

    image_embeddings = models.JSONField(
        null=True,
        blank=True
    )

    is_featured = models.BooleanField()

    is_new_arrival = models.BooleanField()

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "products"

    def __str__(self):
        return self.name


class ProductVariant(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants"
    )

    sku = models.CharField(
        max_length=60,
        unique=True
    )

    attributes = models.JSONField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    discount_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    stock_qty = models.IntegerField()

    low_stock_threshold = models.IntegerField(default=3)

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "product_variants"

    def __str__(self):
        return self.sku