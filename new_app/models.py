from django.db import models
from rest_framework.fields import BooleanField

# Create your models here.

class Books(models.Model):
    title = models.CharField(max_length=30)
    author = models.CharField(max_length=20)
    published_date = models.DateField()
    isbn = models.CharField(max_length=15,unique=True)
    category = models.CharField(max_length=30)
    is_available = models.BooleanField(default=True)