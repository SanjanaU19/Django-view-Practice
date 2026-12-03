from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def Add(a,b):
    return a + b

def Addition(request):
    a = 20
    b = 10
    result = Add(a,b)
    return HttpResponse(f"The addition of  {a} + {b} = {result}")

def Sub(c,d):
    return c - d

def Substraction(request):
    c = 30
    d = 10
    res = Sub(c,d)
    return HttpResponse(f"The substraction of  {c} - {d} = {res}")

def mul(p,q):
    return p * q

def Multiplication(request):
    p = 30
    q = 2

    res1 = mul(p,q)
    return HttpResponse(f"The Multiplication of {p} * {q} == {res1}")

def div(num1,num2):
    return num1 // num2

def Division(request):
    num1 = 100
    num2 = 20

    res2 = div(num1,num2)
    return HttpResponse(f"The division of {num1} / {num2} = {res2}")


    