from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def eat_pizza(request):
    
    return HttpResponse("I LOVE PIZZA!!!")


def eat_ghormesabzi(request):
    
    return HttpResponse("I LOVE Ghormesabzi and This is a Iraninan Original food!!!")