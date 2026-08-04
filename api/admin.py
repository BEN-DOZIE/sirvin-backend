from django.contrib import admin
from .models import Category, Product, Cart, CartItem, Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("order_number", "tracking_id", "user", "full_name", "total_amount", "payment_status", "fulfillment_status", "created_at")
    list_filter = ("payment_status", "fulfillment_status")
    search_fields = ("order_number", "tracking_id", "full_name", "user__email")
    list_editable = ("fulfillment_status",)
    inlines = [OrderItemInline]


admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)
