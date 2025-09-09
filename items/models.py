
from django.db import models
from django import forms

class LostItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    date = models.DateField()
    contact = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class FoundItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    date = models.DateField()
    contact = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class LostItemForm(forms.ModelForm):
    class Meta:
     model = LostItem
     fields = ['name' ,'description', 'location','date' , 'contact']

class FoundItemForm(forms.ModelForm):
    class Meta:
        model = FoundItem
        fields = ['name' ,'description', 'location','date' , 'contact']