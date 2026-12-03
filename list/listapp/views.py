from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def largest_element(request):
    nums = [10, 25, 5, 40, 15]
    largest = nums[0]
    for num in nums:
        if num > largest:
            largest = num
    return HttpResponse(f"largest elemnet of list = {largest}")

def smallest_element(request):
    nums = [10, 25, 5, 40, 15]
    smallest = nums[0]
    for num in nums:
        if num < smallest:
            smallest = num
    return HttpResponse(f"The smallest Element = {smallest}") 

def second_largest(request):
    nums = [10, 25, 5, 40, 15]
    largest = float('-inf')
    second_largest = float('-inf')

    for num in nums:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num
    return HttpResponse(f"Second Largest = {second_largest}")

def remove_duplicates(request):
    nums = [1, 2, 3, 2, 4, 1, 5]
    res = []

    for num in nums:
        if num not in res:
            res.append(num)
    return HttpResponse(f"List Without Duplicates = {res}")




