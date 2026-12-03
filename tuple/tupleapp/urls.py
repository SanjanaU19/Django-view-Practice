from django.urls import path
from . import views

urlpatterns = [
    path('display/',views.display_tuple),
    path('length/',views.tuple_length),
    path('search/',views.search_element),
    path('count/',views.count_element),
]
