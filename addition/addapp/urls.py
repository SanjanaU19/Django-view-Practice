from django.urls import path
from . import views

urlpatterns = [ 
    path('addition/',views.Addition),
    path('Sub/', views.Substraction),
    path("mul/",views.Multiplication),
    path("div/",views.Division),
]