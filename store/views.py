from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.


def say_store(request):
    return HttpResponse("WelCome TO Store!!!")

def say_hello(request):
    return HttpResponse("Hello World!!!")

def say_bye(request):
    return HttpResponse("GoodBye!!!")

def say_123(request):
    return HttpResponse("This is the number of: 123!!!")

def somthing(request, num):
    print(num)
    print(type(num))
    return HttpResponse("This is the number of somthing: 123!!!")