from django.db import models
class Product(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    stock = models.IntegerField(default=10)

    def _str_(self):
        return self.name

# Create your models here.
