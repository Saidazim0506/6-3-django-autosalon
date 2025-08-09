from django.db import models

# Create your models here.


class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return f"{self.name}"

class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE)
    model = models.CharField(max_length=100, unique=True)
    price = models.IntegerField()

    def __str__(self):
        return f"{self.brand.name} {self.model} - ({self.price}$)"