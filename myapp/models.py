from django.db import models

# Create your models here.
class Category(models.Model):
    category_id=models.CharField(max_length=20)
    category_name=models.CharField(max_length=20)

