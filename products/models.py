from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.FloatField()
    description = models.TextField()
    category = models.CharField(max_length=100)
    rating = models.FloatField(default=0)
    image = models.ImageField(upload_to='products/')  # 📸
    is_cold = models.BooleanField(default=False)      # ❄️

    def __str__(self):
        return self.name