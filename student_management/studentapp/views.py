from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def display_students(request):
    students = [
    {"name": "Amit", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Rahul", "marks": 65},
    {"name": "Sneha", "marks": 35},
    {"name": "Karan", "marks": 78}
    ]
    res = ""
    for s in students:
        for i,v in s.items():
            res += f"{i} = {v}<br>"
    return HttpResponse(res)

def topper_student(request):
    students = [
    {"name": "Amit", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Rahul", "marks": 65},
    {"name": "Sneha", "marks": 35},
    {"name": "Karan", "marks": 78}]

    topper = 0
    name= ""
    for s in students:
        if s["marks"] > topper:
            topper = s["marks"]
            name = s["name"]
    return HttpResponse(f"The topper is {name} = {topper}")

def passed_students(request):
    students = [
    {"name": "Amit", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Rahul", "marks": 65},
    {"name": "Sneha", "marks": 35},
    {"name": "Karan", "marks": 78}]
    res = ""
    for s in students:
        if s["marks"] >= 40:
            res += f"{s['name']} = {s['marks']}<br>"
    return HttpResponse(res)

def calculate_average(request):
    students = [
    {"name": "Amit", "marks": 85},
    {"name": "Priya", "marks": 92},
    {"name": "Rahul", "marks": 65},
    {"name": "Sneha", "marks": 35},
    {"name": "Karan", "marks": 78}]

    total = 0
    count = 0
    for s in students:
        total += s["marks"]
        count += 1
    avg = total / count
    return HttpResponse(avg)

