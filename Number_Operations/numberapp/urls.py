from django.urls import path
from . import views

urlpatterns = [
    path('sum/',views.sum_of_digits),
    path('reverse/',views.reverse_number),
    path('table/',views.multiplication_table),
    path('count/',views.count_digits),
]