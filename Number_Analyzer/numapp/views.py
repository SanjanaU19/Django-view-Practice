from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def largest_number(request):
    a = 10
    b = 20
    c = 15

    if a >= b and a >= c:
        return HttpResponse(f"{a} is gratest")
    elif b >= a and c >= a:
        return HttpResponse(f"{b} is gratest")
    else:
        return HttpResponse(f"{c} is gratest")

def smallest_number(request):
    a = 15
    b = 20
    c = 12

    if a <= b and a <= c:
        return HttpResponse(f"{a} is smallest")
    elif b <= a and b <= c:
        return HttpResponse(f"{b} is smallest")
    else:
        return HttpResponse(f"{c} is smallest")

def palindrome_number(request):
    num = 1234
    original = num
    reverse = 0

    while num > 0:
        d = num % 10
        reverse = reverse * 10 + d
        num //= 10
    
    if original == reverse:
        return HttpResponse(f"{original} is palindrome number")
    else:
        return HttpResponse(f"{original} is not a palindome")
    

        
