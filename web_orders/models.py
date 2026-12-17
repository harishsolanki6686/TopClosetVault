from django.db import models
from users.models import User
from web_items.models import WebItem


class WebOrder(models.Model):

    user = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name='orders',
    null=True,
    blank=True
    )

    item = models.ForeignKey(
    WebItem,
    on_delete=models.CASCADE,
    related_name='orders',
    null=True,
    blank=True
    )

    quantity = models.IntegerField(default=1)

    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    order_status = models.CharField(
        max_length=50,
        default='Pending'
    )

    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id}"