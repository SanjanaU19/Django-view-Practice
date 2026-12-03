from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def display_set(request):
    numbers = {10, 20, 30, 40, 50}
    res = ""
    for num in numbers:
        res += f"{num}<br>"
    return HttpResponse(res)

def add_element(request):
    numbers = {10, 20, 30, 40, 50}
    numbers.add(60)
    res = ""
    for num in numbers:
        res += f"{num}<br>"
    return HttpResponse(res)

def remove_element(request):
    numbers = {10, 20, 30, 40, 50}
    numbers.remove(30)
    res = ""
    for num in numbers:
        res += f"{num}<br>"

    return HttpResponse(res)

def check_element(request):
    numbers = {10, 20, 30, 40, 50}
    target = 30
    if target in numbers:
        return HttpResponse("Element Found")
    else:
        return HttpResponse("Element Not Found")