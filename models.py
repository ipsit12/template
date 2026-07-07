from django.db import models

# Create your models here.
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=100)
    message=models.CharField(max_length=100)
class Profile(models.Model):
    name=models.CharField(max_length=100)
    image=models.ImageField(upload_to='photo/')
  