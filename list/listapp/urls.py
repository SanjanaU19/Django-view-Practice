from django.urls import path
from . import views

urlpatterns = [
    path('largest/', views.largest_element),
    path('smallest/', views.smallest_element),
    path('second-largest/', views.second_largest),
    path('duplicates/', views.remove_duplicates),
]