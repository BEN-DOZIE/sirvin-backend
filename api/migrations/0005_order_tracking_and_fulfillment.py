import uuid

from django.db import migrations, models


def set_tracking_ids(apps, schema_editor):
    Order = apps.get_model("api", "Order")
    for order in Order.objects.filter(tracking_id__isnull=True):
        order.tracking_id = f"TRK-{uuid.uuid4().hex[:10].upper()}"
        order.save(update_fields=["tracking_id"])


class Migration(migrations.Migration):
    dependencies = [("api", "0004_order_payment_reference")]

    operations = [
        migrations.AddField(
            model_name="order",
            name="fulfillment_status",
            field=models.CharField(choices=[("pending", "Pending"), ("processing", "Processing"), ("delivered", "Delivered")], default="pending", max_length=12),
        ),
        migrations.AddField(
            model_name="order",
            name="tracking_id",
            field=models.CharField(blank=True, editable=False, max_length=24, null=True, unique=True),
        ),
        migrations.RunPython(set_tracking_ids, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="order",
            name="tracking_id",
            field=models.CharField(editable=False, max_length=24, unique=True),
        ),
    ]
