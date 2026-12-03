from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def display_student(request):
    student = {
        "name": "Sanjana",
        "age": 21,
        "marks": 85
    }
    res = ""
    for i , v in student.items():
        res += f"{i} = {v} <br>"
    return HttpResponse(f"{res}")

def add_item(request):
    student = {
        "name": "Sanjana",
        "age": 21,
        "marks": 85
    }
    student["city"] = "Pune"
    res = ""
    for i , v in student.items():
        res += f"{i} = {v}<br>"
    return HttpResponse(res)

def update_marks(request):
    student = {
        "name": "Sanjana",
        "age": 21,
        "marks": 85
    }
    student["marks"] = 95
    res = ""
    for i , v in student.items():
        res += f"{i} = {v}<br>"
    return HttpResponse(res)

def search_key(request):
    student = {
        "name": "Sanjana",
        "age": 21,
        "marks": 85
    }

    for i in student.keys():
        if i == "name":
            return HttpResponse("Key Found")
        else:
            return HttpResponse("Key Not Found")






