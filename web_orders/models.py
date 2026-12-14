from django.db import models

class WebOrder(models.Model):
    customer_name = models.CharField(max_length=150)
    product_name = models.CharField(max_length=200)
    quantity = models.IntegerField(default=1)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    order_status = models.CharField(max_length=50, default='Pending')
    order_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name