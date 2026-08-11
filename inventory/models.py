from django.db import models

# Create your models here.
class Items(models.Model):
    name = models.CharField(max_length=50)
    company = models.CharField(max_length=50)
    image = models.ImageField(upload_to="items/")
    desc = models.TextField()
    stock = models.PositiveBigIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ID : {self.id} | Item Name : {self.name} | Item Company : {self.company} | Item Description : {self.desc} | Item Stock : {self.stock} | Item Created at : {self.created_at}"