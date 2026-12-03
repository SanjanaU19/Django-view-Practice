from django.urls import path
from . import views

urlpatterns = [
    path('display/',views.display_student),
    path('add/',views.add_item),
    path('update/',views.update_marks),
    path('search/',views.search_key),
]