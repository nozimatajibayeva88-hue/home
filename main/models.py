from django.db import models
from django.core.validators import FileExtensionValidator
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"PK {self.pk}, Nomi: {self.name}"


class Announcement(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(decimal_places=2, max_digits=10)
    views = models.IntegerField(default=0)
    image = models.ImageField(
        upload_to='image/',
        null=True,
        blank=True,
        validators=[FileExtensionValidator(['jpg'])]
    )
    description = models.CharField(max_length=200)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"PK {self.pk}, Nomi: {self.name}"


class Comment(models.Model):
    text = models.CharField(max_length=300)
    created = models.DateTimeField(auto_now_add=True)
    announcement = models.ForeignKey(Announcement, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)