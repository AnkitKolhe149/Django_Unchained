from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("You are at Home Page")
    return render(request, 'website/index.html')

def about(request):
    # return HttpResponse("You are at About Page")
    return render(request, 'website/index.html')

def contact(request):
    # return HttpResponse("You are at Contact Page")
    return render(request, 'website/index.html')