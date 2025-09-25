from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100)
    photo=models.ImageField(upload_to='images')
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    created_at=models.DateTimeField(auto_now_add=True) 
    updated_at=models.DateTimeField(auto_now=True)
    address=models.TextField()

    def __str__(self):
        return self.name


