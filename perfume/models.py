from django.db import models

class Perfume(models.Model):
    name = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    fragrance_type = models.CharField(max_length=50)
    gender = models.CharField(max_length=10)
    size_ml = models.IntegerField()
    price = models.FloatField()
    stock = models.IntegerField()
    launch_year = models.IntegerField()
    rating = models.FloatField()
    description = models.TextField()

    # IMAGE FIELD
    image = models.ImageField(upload_to='perfumes/', null=True, blank=True)

    def __str__(self):
        return self.name