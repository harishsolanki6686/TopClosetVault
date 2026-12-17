from django.db import models
from users.models import User
from web_items.models import WebItem


class WebInspection(models.Model):

    item = models.ForeignKey(
    WebItem,
    on_delete=models.CASCADE,
    related_name='inspections',
    null=True,
    blank=True
    )

    inspector = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    related_name='inspections',
    null=True,
    blank=True
    )

    inspection_status = models.CharField(max_length=50)

    remarks = models.TextField(blank=True)

    inspection_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.item.product_name