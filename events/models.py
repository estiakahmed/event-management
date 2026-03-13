from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    
    def __str__(self):
        return self.name
    
class Event(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=100)
    category = models.ForeignKey('Category', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='events/', null=True, blank=True)
    
    def __str__(self):
        return self.name
    
    
class Participant(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    event = models.ManyToManyField(Event)
    
    def __str__(self):
        return self.name
    
    
    
