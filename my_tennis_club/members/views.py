from django.shortcuts import render
from django.http import HttpResponse

def members(request):
    
    return HttpResponse("hello world")


from django.http import HttpResponse
from django.template import loader

def members(request):
    template = loader.get_templae('myfirst.html')
    return HttpResponse(template.render())

