# pathfinder/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.map_view, name='map_view'),
    path('api/get_path/', views.get_shortest_path, name='get_shortest_path'),
    path('api/compare_algorithms/', views.compare_algorithms, name='compare_algorithms'),
    path('api/clear_cache/', views.clear_cache, name='clear_cache'),
]