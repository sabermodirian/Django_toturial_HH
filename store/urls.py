from django.urls import path

from .views import say_123, say_bye, say_hello, say_store


urlpatterns = [
    
    path('hello/', say_hello, name='say_hello'),
    path('', say_store, name='say_store'),
    path('123/', say_123, name='say_123'),
    path('bye/', say_bye, name='say_bye'),
]
