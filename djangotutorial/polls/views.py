from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def index(request):
    return HttpResponse("Hello, Rudra. You're at the polls index.")

def secret(request):
    return HttpResponse("Rudra is a very good boy.")