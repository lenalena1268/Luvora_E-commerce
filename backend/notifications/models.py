
from django.db import models
from django.conf import settings
from products.models import Product


class Notification(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    type = models.CharField(max_length=30)

    title = models.CharField(max_length=150)

    message = models.TextField(
        null=True,
        blank=True
    )

    link_type = models.CharField(
        max_length=30,
        null=True,
        blank=True
    )

    link_id = models.BigIntegerField(
        null=True,
        blank=True
    )

    send_in_app = models.BooleanField(default=True)

    send_email = models.BooleanField()

    audience = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    created_by_admin_id = models.BigIntegerField(
        null=True,
        blank=True
    )

    scheduled_at = models.DateTimeField(
        null=True,
        blank=True
    )

    sent_at = models.DateTimeField(
        null=True,
        blank=True
    )

    read_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "notifications"

    def __str__(self):
        return self.title

class Offer(models.Model):

    title = models.CharField(max_length=120)

    description = models.TextField(
        null=True,
        blank=True
    )

    banner_image_url = models.TextField(
        null=True,
        blank=True
    )

    discount_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="offers"
    )

    starts_at = models.DateTimeField(
        null=True,
        blank=True
    )

    ends_at = models.DateTimeField(
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "offers"

    def __str__(self):
        return self.title