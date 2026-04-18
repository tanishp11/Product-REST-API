from django.db import models

# Create your models here.

from category.models import  Category

class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.FloatField()
    description=models.TextField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name="products")
    created_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
