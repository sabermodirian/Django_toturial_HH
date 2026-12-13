from django.urls import path

from .views import say_123, say_bye, say_hello, say_store,somthing


urlpatterns = [
    
    path('hello/<pname>', say_hello, name='say_hello'),
    path('', say_store, name='say_store'),
    path('123/', say_123, name='say_123'),
    path('bye/', say_bye, name='say_bye'),
    path('somthing/<int:num>/', somthing, name='somthing'),
]
