from django.shortcuts import render

from django.http import HttpResponse

def inicio(request):
    return HttpResponse("<h1>Olá! Este é meu primeiro site</h1>")