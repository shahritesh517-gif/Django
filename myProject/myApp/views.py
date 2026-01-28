from django.shortcuts import render
from . import models

def home(request):
    products = models.Product.objects.all()  # get all products
    return render(request, 'home.html', {'products': products})  # key must match template

def about(request):
    return render(request, "about.html", {})

def contact(request):  
    return render(request, "contact.html", {})