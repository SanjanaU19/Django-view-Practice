from django.urls import path
from . import views

urlpatterns = [
    path('display/',views.display_set),
    path('add/',views.add_element),
    path('remove/',views.remove_element),
    path('check/',views.check_element),
]