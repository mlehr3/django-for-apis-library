# books/models.py

from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    isbn13 = models.CharField(max_length=100)

    def __str__(self):
        return self.title
