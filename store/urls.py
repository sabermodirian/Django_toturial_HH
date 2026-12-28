from django.urls import path

from .views import show_data
from .views_exercise import show_data_exercise


urlpatterns = [
    
    path('', show_data, name='show_data'),
path('exercise/', show_data_exercise, name='exercise'),
]
