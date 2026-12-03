from django.urls import path
from . import views

urlpatterns = [ 
    path('display/',views.display_students), 
    path('topper/',views.topper_student),
    path('passed/',views.passed_students),
    path('avg/',views.calculate_average),
]