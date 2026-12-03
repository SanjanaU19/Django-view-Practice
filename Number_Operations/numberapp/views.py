from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def sum_of_digits(request):
    total = 0
    num = 12345

    while num > 0:
        d = num % 10 
        total += d
        num //= 10
    return HttpResponse(f"Sum of all digits = {total}")

def reverse_number(request):
    num = 12345
    reverse = 0
    while num > 0:
        d = num % 10 
        reverse = reverse * 10 + d
        num //= 10
    return HttpResponse(f"The reverse number is = {reverse}")

def multiplication_table(request):
    num = 5
    res = ""

    for i in range(1,11):
        res += f"{num} * {i} = {num * i}<br>"
    return HttpResponse(res)

def count_digits(request):
    num = 9876434
    count = 0
    while num > 0:
        d = num % 10 
        num //= 10
        count += 1
    return HttpResponse(f"Count of digits = {count}")