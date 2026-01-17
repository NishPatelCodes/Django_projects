from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request,"index.html")

def about(request):
    return HttpResponse("About page")

def contact(request):
    return HttpResponse("Contact page")

def services(request):
    return HttpResponse("Services page")

def products(request):
    return HttpResponse("Products page")
