from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def uppercase_string(request):
    s1 = "python"
    res = s1.upper()
    return HttpResponse(f"The UpperCase string = {res}")

def lowercase_string(request):
    s = "PROGRAMMING"
    r = s.lower()
    return HttpResponse(f"The Lowercase String is = {r}")

def count_vowels(request):
    s = "Python Programming"
    count = 0

    for ch in s:
        if ch in "aeiouAEIOU":
            count += 1
    return HttpResponse(f"The count of Vowesl = {count}")

def count_words(request):
    s = "Python is easy to learn"
    count = 0
    word = ""
    for ch in s:
        if ch != " ":
            word += ch
        else:
            if word != "":
                count += 1
                word = "" 
    if word != "":
        count += 1
    return HttpResponse(f"The count of words = {count}")



