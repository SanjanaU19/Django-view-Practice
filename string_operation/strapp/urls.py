from django.urls import path
from . import views

urlpatterns = [
    path('upper/',views.uppercase_string),
    path('lower/',views.lowercase_string),
    path('count/',views.count_vowels),
    path('word/',views.count_words),
]