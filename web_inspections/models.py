from django.db import models

class WebInspection(models.Model):
    product_name = models.CharField(max_length=200)
    inspector_name = models.CharField(max_length=150)
    inspection_status = models.CharField(max_length=50)
    remarks = models.TextField()
    inspection_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name