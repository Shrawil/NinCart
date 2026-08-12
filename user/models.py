from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=255) 
    role = models.CharField(max_length=10, default="user")   

    def __str__(self):
        return f"{self.id} | {self.username} | {self.role}"