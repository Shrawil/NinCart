from django.db import models
from user.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.name


class Items(models.Model):
    name = models.CharField(max_length=50)
    company = models.CharField(max_length=50)
    image = models.ImageField(upload_to="items/")
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
    )
    price = models.PositiveIntegerField(default=0)
    desc = models.TextField()
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    order_count = models.PositiveBigIntegerField(default=0)

    def __str__(self):
        return f"{self.id} | {self.name} | {self.company}"