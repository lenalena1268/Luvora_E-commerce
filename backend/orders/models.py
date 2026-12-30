from django.db import models
from django.conf import settings
from products.models import ProductVariant


class Coupon(models.Model):

    code = models.CharField(
        max_length=50,
        unique=True
    )

    discount_type = models.CharField(max_length=20)

    discount_value = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    min_purchase = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    expires_at = models.DateTimeField(
        null=True,
        blank=True
    )

    usage_limit = models.IntegerField(
        null=True,
        blank=True
    )

    uses_per_customer = models.IntegerField(
        null=True,
        blank=True
    )

    used_count = models.IntegerField()

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "coupons"

    def __str__(self):
        return self.code

class Order(models.Model):

    order_number = models.CharField(
        max_length=50,
        unique=True
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="orders"
    )

    coupon = models.ForeignKey(
        Coupon,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="orders"
    )

    shipping_address = models.JSONField()

    contact_phone = models.CharField(
        max_length=20,
        null=True,
        blank=True
    )

    delivery_instructions = models.TextField(
        null=True,
        blank=True
    )

    subtotal = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    delivery_charge = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=30,
        default="pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "orders"

    def __str__(self):
        return self.order_number

class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="order_items"
    )

    product_name = models.CharField(max_length=150)

    variant_label = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    quantity = models.IntegerField()

    class Meta:
        db_table = "order_items"

    def __str__(self):
        return f"{self.product_name} - {self.quantity}"

class Payment(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="payments"
    )

    method = models.CharField(max_length=20)

    status = models.CharField(
        max_length=30,
        default="pending"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    gateway_txn_id = models.CharField(
        max_length=255,
        null=True,
        blank=True
    )

    paid_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "payments"

    def __str__(self):
        return f"{self.order.order_number} - {self.status}"