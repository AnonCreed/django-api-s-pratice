from django.db import models

class House(models.Model):
    title = models.CharField(max_length=100)
    address = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    bedrooms = models.IntegerField()
    bathrooms = models.IntegerField()
    listed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Owner(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    houses = models.ManyToManyField(House, blank=True)

    def __str__(self):
        return self.name
