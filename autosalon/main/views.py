from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from .models import Car

# Create your views here.

def brand_list(request: HttpRequest):
    car = Car.objects.all()
    return HttpResponse(car)

def car_list(request: HttpRequest):
    return HttpResponse("Bu Car sahifasi")


