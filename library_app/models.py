from django.db import models

# Create your models here.
class Book(models.Model):
    Title = models.CharField(max_length=100)
    Author = models.CharField(max_length=50)
    Publication_year = models.CharField(max_length=50)
    Summary = models.TextField(blank=False, null=False)
    Availability_Status = models.CharField(default="Available", blank=False, null=False)
    ISBN = models.CharField(default="", blank=False, null=False)

    def __str__(self):
        return self.Title


# class User(models.Model):
#     Name = models.CharField(max_length=50)
#     Email = models.EmailField(blank=False, null=False)

# class Librarian(models.Model):
#     Username = models.CharField(max_length=50)
#     Password = models.CharField(blank=False, null=False)        