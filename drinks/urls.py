from django.urls import path

from .views import  say_coffee, say_eat


urlpatterns = [
    
    path('eat/', say_eat, name='say_eat'),
    path('coffee/', say_coffee, name='say_coffee'),

]
