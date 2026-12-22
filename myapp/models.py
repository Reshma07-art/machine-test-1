from django.db import models

# Create your models here.
class Category(models.Model):
    category_id=models.CharField(max_length=20)
    category_name=models.CharField(max_length=20)

class Food(models.Model):
    food_name=models.CharField(max_length=20)
    food_price=models.IntegerField()
    category=models.ForeignKey(