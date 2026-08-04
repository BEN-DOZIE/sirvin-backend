import uuid
from datetime import timedelta

from django.contrib.auth.models import User
from django.db import models
from django.utils import timezone


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    fit = models.CharField(max_length=255, blank=True)
    in_stock = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name="products"
    )
    image = models.ImageField(
        upload_to="products/",
        blank=True,
        null=True
    )

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.name


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart #{self.id} ({self.user.email})"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ("cart", "product")

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"


class Order(models.Model):
    PAYMENT_PENDING = "Pending"
    PAYMENT_PAID = "Paid"
    PAYMENT_FAILED = "Failed"
    PAYMENT_STATUS_CHOICES = [
        (PAYMENT_PENDING, "Pending"),
        (PAYMENT_PAID, "Paid"),
        (PAYMENT_FAILED, "Failed"),
    ]
    FULFILLMENT_PENDING = "pending"
    FULFILLMENT_PROCESSING = "processing"
    FULFILLMENT_DELIVERED = "delivered"
    FULFILLMENT_STATUS_CHOICES = [
        (FULFILLMENT_PENDING, "Pending"),
        (FULFILLMENT_PROCESSING, "Processing"),
        (FULFILLMENT_DELIVERED, "Delivered"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    order_number = models.CharField(max_length=20, unique=True, editable=False)
    tracking_id = models.CharField(max_length=24, unique=True, editable=False)
    payment_reference = models.CharField(max_length=100, unique=True, null=True, blank=True)

    # Delivery information captured at checkout
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    payment_status = models.CharField(
        max_length=10, choices=PAYMENT_STATUS_CHOICES, default=PAYMENT_PENDING
    )
    fulfillment_status = models.CharField(
        max_length=12, choices=FULFILLMENT_STATUS_CHOICES, default=FULFILLMENT_PENDING
    )
    estimated_delivery_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"SVA-{uuid.uuid4().hex[:8].upper()}"
        if not self.tracking_id:
            self.tracking_id = f"TRK-{uuid.uuid4().hex[:10].upper()}"
        if not self.estimated_delivery_date:
            self.estimated_delivery_date = (timezone.now() + timedelta(days=5)).date()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.order_number


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    # Kept nullable + a name/price snapshot so an order stays intact even
    # if the underlying Product is later edited or deleted.
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    product_name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product_name}"
