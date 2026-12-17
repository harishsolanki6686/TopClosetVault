from django.db import models


class WebDesigner(models.Model):
    designer_name = models.CharField(max_length=150)
    brand_name = models.CharField(max_length=150)
    description = models.TextField()
    country = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.designer_name