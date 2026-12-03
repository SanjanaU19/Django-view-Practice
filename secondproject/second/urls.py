from django.urls import path
from . import views

urlpatterns = [
   path('check/',views.even_odd),
   path('positive/',views.positive_negative),
   path('fact/',views.factorial),
   path('pri/',views.prime_check),
]