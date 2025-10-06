from django.db import models

# Create your models here.
class Author(models.Model):
    fname= models.CharField(max_length=100)
    lname= models.CharField(max_length=100)
    dob = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f'{self.fname},{self.lname}'
    
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField()

    def __str__(self):
        return self.title