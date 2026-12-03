from django.shortcuts import render
from django.http import HttpResponse 

# Create your views here.
def even_odd(request):
    num = 10
    if num % 2 == 0:
        return HttpResponse("Even")
    else:
        return HttpResponse("Odd")


def positive_negative(request):
    num1 = 20
    if num1 > 0:
        return HttpResponse("Positive")
    else:
        return HttpResponse("Negative")


def factorial(request):
    num = 5
    fact = 1
    for i in range(1,num+1):
        fact *= i
    return HttpResponse(f"Factorial of {num} is {fact}")


def prime_check(request):
    num = 7
    is_prime = True

    if num <= 1:
        is_prime = False
    else:
        for i in range(2,num//2+1):
            if num % i == 0:
                is_prime = False
                break
    if is_prime:
        return HttpResponse(f"{num} is prime")
    else:
        return HttpResponse(f"{num} is not prime")


    