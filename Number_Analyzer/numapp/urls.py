from django.urls import path
from . import views

urlpatterns = [
    path('greter/',views.largest_number),
    path('smaller/',views.smallest_number),
    path('palindrome/',views.palindrome_number),
]