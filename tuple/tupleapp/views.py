from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def display_tuple(request):
    nums = (10, 20, 30, 20, 40, 20, 50)
    res = ""
    for num in nums:
        res += f"{num} <br>"
    return HttpResponse(res)

def tuple_length(request):
    nums = (10, 20, 30, 20, 40, 20, 50)
    count = 0
    for num in nums:
        count += 1
    return HttpResponse(count)

def search_element(request):
    nums = (10, 20, 30, 20, 40, 20, 50)
    target = 30

    if target in nums:
        return HttpResponse(f"{target} is Present")
    else:
        return HttpResponse(f"{target} is Absent")

def count_element(request):
    nums = (10, 20, 30, 20, 40, 20, 50)
    res = nums.count(20)
    return HttpResponse(res)







