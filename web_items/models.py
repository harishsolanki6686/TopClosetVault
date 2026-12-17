from django.db import models
from web_designers.models import WebDesigner


class WebItem(models.Model):
    designer = models.ForeignKey(
        WebDesigner,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='items'
    )

    product_name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name