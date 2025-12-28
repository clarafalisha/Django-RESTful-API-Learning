from django.db import models
import uuid

class Product(models.Model):    
    name = models.CharField(max_length=100)
    sku = models.CharField(max_length=30)
    description = models.CharField(max_length=100)
    shop = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    price = models.IntegerField()
    discount = models.IntegerField()
    category = models.CharField(max_length=30)
    stock = models.IntegerField()
    is_available = models.BooleanField(default=True)
    picture = models.CharField(max_length=100)

# Create your models here.
