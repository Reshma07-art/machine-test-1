from django.db import models

# Create your models here.
class Category(models.Model):
    category_id=models.CharField(primary_key=True)
    category_name=models.CharField(max_length=20)

class Food(models.Model):
    food_name=models.CharField(max_length=20)
    food_price=models.IntegerField()
    field_name =models.CharField(max_length=20)
    category=models.ForeignKey( models.ForeignKey(Category,on_delete=models.CASCADE))
    food_image = models.ImageField(upload_to='food/')
