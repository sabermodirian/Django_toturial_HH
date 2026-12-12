from django.urls import path

from .views import eat_ghormesabzi, eat_pizza


urlpatterns = [
    
    path('pizza/', eat_pizza, name='eat_pizza'),
    path('ghormesabzi/', eat_ghormesabzi, name='eat_ghormesabzi'),

]
