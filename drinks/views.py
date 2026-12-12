from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def say_eat(request):
    
    return HttpResponse("I LOVE Eat!!!")


def say_coffee(request):
    
    return HttpResponse("I LOVE Coffee and This is a Brazilian Original drunk!!!")